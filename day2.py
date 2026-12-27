def get_category(age: int) ->str:
    if age<= 10:
        print (f"{age} -> younger")
    elif age <=18:
        print(f"{age} -> young")
    else:
        print(f"{age} -> mid")

    return             
print(get_category)


get_category(int(input("enter your number")))