#TAX BRACKET CALCULATOR
def tax_bracket(income: float) -> str:
  """Returns the tax bracket label based on income."""
  if income<30000:
    return "Low"
  elif income<100000:
    return "Middle"
  else:
    return "High"


#LOAN ELIGIBILITY
def eligible_for_loan(
    age: int, credit_score: int, debt_to_income: float
) -> bool:
  """Checks if an applicant meets all loan eligibility criteria."""
  if age>=21 and credit_score>=650 and debt_to_income<0.4:
    return True
  else:
    return False


#DISCOUNT DETERMINATION
def apply_discount(purchase_total: float, is_member: bool) -> float:
  """Calculates the final purchase total after applying applicable discounts."""
  if is_member and purchase_total>200:
    discount=0.20
  elif not is_member and purchase_total>200:
    discount=0.10
  elif is_member and purchase_total<200:
    discount=0.05
  else:
    discount=0.0

  return round(purchase_total * (1 - discount), 2)


#TEMPERATURE ADVISORY
def weather_advice(temp_c: float) -> str:
  """Returns clothing or hydration advice based on temperature in Celsius."""
  if temp_c<=0:
    return "Wear a coat"
  elif temp_c<=15:
    return "Light jacket"
  elif temp_c<=25:
    return "T-shirt"
  else:
    return "Stay hydrated"


#PASSWORD STRENGTH CHECKER
def password_strength(pwd: str) -> str:
  """Categorizes password strength as Strong, Medium, or Weak."""
  has_upper=any(char.isupper() for char in pwd)
  has_lower=any(char.islower() for char in pwd)
  has_digit=any(char.isdigit() for char in pwd)
  has_special=any(char in "!@#$%^&*" for char in pwd)

  criteria_met=sum([has_upper, has_lower, has_digit, has_special])

  if len(pwd)>=12 and criteria_met==4:
    return "Strong"
  elif len(pwd)>=8 and criteria_met>=3:
    return "Medium"
  else:
    return "Weak"
