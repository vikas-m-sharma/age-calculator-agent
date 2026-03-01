from datetime import datetime 

def calculate_age(dob):
    """
    dob :- datetime object 
    return :- years months days
    """

    today = datetime.today()
    years = today.year - dob.year
    months = today.month - dob.month
    days = today.day - dob.day

      # fix negative days
    if days < 0:
        months -= 1
        days += 30

    # fix negative months 
    if months < 0:
        years -= 1
        months += 12

  

    return  years, months,days 