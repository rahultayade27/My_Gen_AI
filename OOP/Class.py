class Loan:
    def __init__(self,BankName,Type_of_Loan,IsGov,RateOfIntrest):
        self.BankName = BankName
        self.Type_Of_Loan = Type_of_Loan
        self.IsGov = IsGov
        self.RateOfIntrest = RateOfIntrest


HDFC=Loan("HDFC","HomeLoan",False,12)
SBI=Loan("SBI","CarLoan",True,10)
ICICI=Loan("ICICI","GoldLoan",False,9)
Central=Loan("Central","EducationLoan",True,11)

print(HDFC.BankName,HDFC.Type_Of_Loan,HDFC.IsGov,HDFC.RateOfIntrest)
print(SBI.BankName,SBI.Type_Of_Loan,SBI.IsGov,SBI.RateOfIntrest)
print(ICICI.BankName,ICICI.Type_Of_Loan,ICICI.IsGov,ICICI.RateOfIntrest)
print(Central.BankName,Central.Type_Of_Loan,Central.IsGov,Central.RateOfIntrest)

    

        

