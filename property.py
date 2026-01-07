import math

cost = 500000
downPaymentReg = cost*0.2
downPaymentFHA = cost*0.035
savingsPerMonth = 2500

interestRatePercent = 6.5
r = (interestRatePercent/100)/12
P = downPaymentReg

loanAmount = cost - downPaymentReg

monthlyMortgage = P * (r*(math.pow((1+r), 360))/(math.pow((1+r), 360)-1))
lengthOfMortgage = math.log(monthlyMortgage/(monthlyMortgage-P))

# Calculate how much i need to save up for a 20% down payment
def determineDownPaymentLengthReg():
    yearly = savingsPerMonth*12
    totalYear = math.ceil(downPaymentReg/yearly)
    return totalYear

# Calculate how much i need to save up for a 3.5% down payment
def determineDownPaymentLengthReg():
    yearly = savingsPerMonth*12
    totalYear = math.ceil(downPaymentFHA/yearly)
    return totalYear

def determineMonthlyMortgage():
    return (r*(math.pow((1+r), 360))/(math.pow((1+r), 360)-1))

def determineLengthOfMortgage():
    return math.log(monthlyMortgage/(monthlyMortgage-P))

def determineUFMIP():
    return