class Bank():
    def __init__(self, ac_no, bal):
        self.ac_no = ac_no # Private
        self.bal = bal # Private

    def deposite(self,amount):
        self.bal = bal + amount
    
    def get_bal(self):
        print("balence =", self.bal)
# i/p - ano,balance
ac_no = 1000
bal = 2000
amount = 3000

b1 = Bank(ac_no,bal)
b1.deposite(amount)
b1.get_bal
