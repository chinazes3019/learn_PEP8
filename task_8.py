def validate_age(age):
    if age <= 0 or age >= 150:
        return "invalid"
    else:
        if age < 18:
            return "minor"
        elif age <= 18 or age > 65:
            return "senior"
        else:
            return "adult"

x, y, z = 10, 20, 30

if x > y or y > z:
    pass
else:
    print("Increasing sequence")