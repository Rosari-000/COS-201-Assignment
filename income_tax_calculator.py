# NAME: NWAIZUGBO ROSARI IFUNANYA
# MATRIC NO: BU24SEN1035
# PROGRAMME: SOFTWARE ENGINEERING
# COUSER: COS 201
# ASSIGNMENT
  
  
#The filling status prompt
print("Filing Status:")
print("0 - Single")
print("1 - Married Filing Jointly or Qualifying Widow(er)")
print("2 - Married Filing Separately")
print("3 - Head of Household")
status = int(input("Enter your filing status (0-3): "))

# The prompt for taxable income
income = float(input("Enter your taxable income: "))

#single_filer_brackets
single_brackets = [
    (8350, 0.10),
    (33950, 0.15),
    (82250, 0.25),
    (171550, 0.28),
    (372950, 0.33),
    (float('inf'), 0.35)
]

# The married_filing jointly_brackets also called Qualifyng Widow(er)
married_filing_jointly_brackets = [
    (16700, 0.10),
    (67900, 0.15),
    (137050, 0.25),
    (208850, 0.28),
    (372950, 0.33),
    (float('inf'), 0.35)
 ]
 
 # The married_filing_separately_brackets 
married_filing_separately_brackets = [
    (8350, 0.10),
    (33950, 0.15),
    (68525, 0.25),
    (104425, 0.28),
    (186475, 0.33),
    (float('inf'), 0.35)
]

# The head of household brackets
head_of_household_brackets = [
    (11950, 0.10),
    (45500, 0.15),
    (117450, 0.25),
    (190200, 0.28),
    (372950, 0.33),
    (float('inf'), 0.35)
]

#Dictionary for the filing status
brackets = {
         0:single_brackets,
         1:married_filing_jointly_brackets,
         2:married_filing_separately_brackets,
         3:head_of_household_brackets
 }
 
 # The function to compute tax
def compute_tax(income, brackets):
    tax= 0
    previous_limit = 0
    
  # The loop  
    for limit, rate in brackets:
        if income > limit:
            # Tax the full bracket range
            tax += (limit - previous_limit) * rate
            previous_limit= limit
        else:
            # Tax only the remaining income
            tax+= (income - previous_limit) * rate
            break    
    
    return tax
 
# Calculate and show the tax owed
tax_owed =compute_tax(income, brackets[status]) 
print(f"Your tax is: ${round(tax_owed, 2)}")
