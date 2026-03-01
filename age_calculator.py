from datetime import datetime 

dob_input = input("Enter your date of birth (YYYY-MM-DD): ")

try :

    dob = datetime.strptime(dob_input, "%Y-%m-%d")
    today = datetime.today()   

    age_years = today.year - dob.year
    print("Your age is :", age_years)

except ValueError:
    print("Invalid date format. Please enter the date in YYYY-MM-DD format.")