MIN_AGE = 18
MAX_AGE = 65
MIN_WEIGHT_KG = 50.0

def parser_donor(line):
    parts = line.split(",")
    if len(parts) != 4:
        raise ValueError("expected 4 values: name, age, weight, donated in last 90 days")

    name = parts[0].strip()
    age = int(parts[1].strip())
    weight = float(parts[2].strip())

    answer = parts[3].strip().lower()
    if answer == "yes":
        donated_recently = True
    elif answer == "no":
        donated_recently = False
    else:
        raise ValueError ("donated in last 90 days must in 'yes' or 'no'")

    return {
        "name":name,
        "age":age,
        "weight":weight,
        "donated_recently":donated_recently,
    }

def check_eligibility(donor):
    if donor["age"] < MIN_AGE or donor["age"] > MAX_AGE:
        return "Ineligible - age must be 18-65"
    if donor["weight"] < MIN_WEIGHT_KG:
        return "Ineligible - weight must be at least 50.0KG"
    if donor["donated_recently"]:
        return "Ineligible - must not have donated in last 90 days"
    return "Eligible"

def main():
    line = input("Donor (name, age, weight, donated in last 90 days): ")
    try :
        donor = parser_donor(line)
    except ValueError as error:
        print("Error:",error)
        return
    print(donor["name"]+": "+ check_eligibility(donor))

if __name__ == "__main__":
    main()