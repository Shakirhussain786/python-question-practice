#acc information 
class Account():
    def __init__(self,bal,acc):
        self.balance = bal
        self.account_num = acc
        
    #for debit method
    def debit(self,amount):
        self.balance -= amount
        print("Rs : ",amount,"was debit from your account")
        print("the total bank balance is : ", self.get_balance())
        
        
    #for credit method
    def credit(self, amount):
        self.balance += amount
        print("Rs : ",amount,"are credit in your account")
        print("Now total bank balance is : ", self.get_balance())
        
    #to get return value   
    def get_balance(self):
        return self.balance
        
            
acc1 = Account(5000,929999) 
acc1.debit(5000)
acc1.credit(3500) 
