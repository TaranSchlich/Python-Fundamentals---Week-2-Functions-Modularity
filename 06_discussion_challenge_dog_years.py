"""
Week 2 Discussion Challenge: Dog Years
======================================

Author : Taran Schlichtmann
Course : GB885 - Python Fundamentals

Challenge
---------
Dogs don't age at a flat "two human years per year" - it depends on the dog's
age and weight. The rules:
    - 1st year (any weight)               = 15 human years
    - 2nd year (any weight)               = 9 human years
    - each additional year, by weight:
        small  dog (20 lbs or less)       = +4 human years
        medium dog (21-50 lbs)            = +5 human years
        large  dog (over 50 lbs)          = +6 human years

This function takes a dog's age and weight and returns its age in human years.

Originally posted to the Week 2 discussion as a Google Colab notebook:
https://colab.research.google.com/drive/1Lpwg7MwIxH2UmX2RtTADxUs6457yk9id?usp=sharing
"""


def dog_to_human_age(dog_age, dog_weight):
    """Calculate a dog's age in human years from its age and weight."""

    # Human-year values for each stage of a dog's life
    first_year_age = 15        # 1st year counts as 15 human years
    second_year_age = 9        # 2nd year counts as 9 human years
    small_dog_aging = 4        # small dog (<=20 lbs): +4 per year after age 2
    medium_dog_aging = 5       # medium dog (21-50 lbs): +5 per year after age 2
    large_dog_aging = 6        # large dog (>50 lbs): +6 per year after age 2

    # Build up the human age based on the dog's age
    if dog_age == 1:
        # Only the first year counts
        dog_age_in_human_years = first_year_age
    elif dog_age == 2:
        # First year + second year
        dog_age_in_human_years = first_year_age + second_year_age
    elif dog_age > 2:
        # First 2 years are fixed; every extra year is added at the weight-based rate.
        # (dog_age - 2) is the number of "additional" years beyond the first two.
        if dog_weight <= 20:
            dog_age_in_human_years = first_year_age + second_year_age + ((dog_age - 2) * small_dog_aging)
        if dog_weight >= 21 and dog_weight <= 50:
            dog_age_in_human_years = first_year_age + second_year_age + ((dog_age - 2) * medium_dog_aging)
        if dog_weight > 50:
            dog_age_in_human_years = first_year_age + second_year_age + ((dog_age - 2) * large_dog_aging)

    # Hand the result back to whoever called the function
    return dog_age_in_human_years


if __name__ == "__main__":
    # Sample calls (non-interactive, so the output is reproducible)
    print(f"A 3-year-old, 20 lb dog is {dog_to_human_age(3, 20)} human years old.")   # 28
    print(f"A 6-year-old, 25 lb dog is {dog_to_human_age(6, 25)} human years old.")   # 44
    print(f"A 3-year-old, 40 lb dog is {dog_to_human_age(3, 40)} human years old.")   # 29

    # Interactive version - uncomment to enter your own dog's details:
    #   dog_age = int(input("How old is your dog? "))
    #   dog_weight = int(input("How much does your dog weigh? "))
    #   print(f"Your dog is {dog_to_human_age(dog_age, dog_weight)} human years old!")
