"""
GB885 - Assignment 2: Ben's Cookies (Bake Shop Ordering System)
===============================================================

Author : Taran Schlichtmann
Course : GB885 - Python Fundamentals

Business case
-------------
Ben's Cookies is a specialty bake shop with a limited daily menu of five
cookies that changes each day. Cookies are baked in the morning and are not
remade once they sell out. To keep lines moving, customers may order only one
type of cookie per order. Working as the bake shop's data analyst, this program
prints a daily menu and runs a kiosk ordering system that adjusts inventory.

This is a script version of the assignment originally completed as a Google
Colab notebook:
https://colab.research.google.com/drive/1nsEqTi4I-dA-xHolTN4VxYxOiKobo9-7?usp=sharing

The program was built with incremental development, demonstrating Week 2
concepts: nested dictionaries, modules (datetime), reusable functions with a
parameter, and function design.
"""

import datetime


# ---------------------------------------------------------------------------
# The daily menu: a NESTED dictionary
# ---------------------------------------------------------------------------
# Each cookie name is a key; its value is a sub-dictionary of price and stock.
# Price and stock are stored as numbers (not strings) so we can do math on them.
monday_menu = {
    'choccy chipper':    {'price': 2.50, 'stock': 120},
    'fudgy pudgy':       {'price': 2.50, 'stock': 120},
    'key lime crime':    {'price': 4.25, 'stock': 96},
    'salty sailor':      {'price': 4.40, 'stock': 60},
    'blueberry blooper': {'price': 5.00, 'stock': 60},
}


# ---------------------------------------------------------------------------
# print_menu: reusable enough to print ANY day's menu, not just Monday's
# ---------------------------------------------------------------------------
def print_menu(menu):
    """Print the menu of the day: a title, the date, and each cookie's price.

    Takes the menu as a PARAMETER so the same function works for any daily
    menu that gets passed in.
    """
    print("Ben's Cookies Menu of the Day")
    print(datetime.date.today())

    # Loop over the nested dictionary: one variable for the cookie name,
    # one for its details sub-dictionary.
    for flavor, details in menu.items():
        print(f'{flavor}: ${details["price"]:.2f}')


# ---------------------------------------------------------------------------
# customer_order: the kiosk ordering system (built incrementally)
# ---------------------------------------------------------------------------
def customer_order(menu):
    """Take a customer's order, adjust inventory, and report the total.

    Steps, in order:
      1. Ask which cookie they want.
      2. While it isn't on the menu, notify them and ask for a different cookie.
      3. Ask how many they want.
      4. While there isn't enough stock, let them change the amount or cookie
         (or leave with a goodbye message).
      5. Subtract the order from inventory.
      6. Calculate the total charge and print the order summary.
    """
    # Ask what item they want to order
    item = input('What cookie would you like to order? ')

    # While the item isn't on the menu, notify them and ask for a different one
    while item not in menu:
        print('Item is not on the menu today.')
        item = input('Please order a different cookie: ')

    # Item is on the menu -> now ask how many
    quantity = int(input('How many would you like? '))

    # Check there's enough stock; if not, let the customer adjust
    while menu[item]['stock'] - quantity < 0:
        # Not enough -> notify the customer
        print(f"Sorry, we don't have enough {item}. We only have {menu[item]['stock']} left.")

        # Offer a different amount
        change_quantity = input('Would you like to order a different amount? (Y/N) ')

        if change_quantity == 'Y':
            # Yes -> get the new quantity
            quantity = int(input('How many would you like? '))
        else:
            # No -> offer a different cookie instead
            change_cookie = input('Would you like to order a different cookie? (Y/N) ')

            if change_cookie == 'Y':
                # Yes -> get the new item, and make sure it's on the menu
                item = input('What cookie would you like? ')
                while item not in menu:
                    print('Item is not on the menu today.')
                    item = input('Please order a different cookie: ')
            else:
                # No to both -> thank them for coming and exit
                print('Thank you for coming, goodbye!')
                return

    # An in-stock item and amount are set -> subtract from inventory
    menu[item]['stock'] = menu[item]['stock'] - quantity

    # Calculate the total charge (price * quantity)
    order_total = menu[item]['price'] * quantity

    # Final message: item, quantity, total, and a thank you
    print(f'You ordered {quantity} {item}.')
    print(f'Your order total is ${order_total:.2f}.')
    print('Thank you for your business!')


# ---------------------------------------------------------------------------
# Tuesday's menu - used to test that the functions work for ANY daily menu
# ---------------------------------------------------------------------------
tuesday_menu = {
    'merry berry':          {'price': 2.00, 'stock': 120},
    'funky monkey':         {'price': 2.50, 'stock': 108},
    'teddy turtle':         {'price': 3.50, 'stock': 108},
    'snickerdoodle poodle': {'price': 4.25, 'stock': 96},
    'lost in spice':        {'price': 5.00, 'stock': 24},
}


if __name__ == "__main__":
    # print_menu runs without prompts, so the output is reproducible.
    print_menu(monday_menu)

    # customer_order is interactive (it uses input()). Uncomment a line below
    # to try it, then follow the prompts:
    #   customer_order(monday_menu)
    #   customer_order(tuesday_menu)
