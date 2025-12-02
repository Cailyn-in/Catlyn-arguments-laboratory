def describe_pet(animal_type, pet_name):
    print(f"I have a {animal_type} and its name is {pet_name}.")

describe_pet("dog", "Buddy")
describe_pet("cat", "Whiskers")
describe_pet("parrot", "Kiwi")

describe_pet("hamster", "Nibbles")

describe_pet(pet_name="Shadow", animal_type="rabbit")