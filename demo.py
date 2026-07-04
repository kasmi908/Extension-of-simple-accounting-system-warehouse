from accounting_system import Manager

manager = Manager(initial_balance=100)

@manager.assign("sale")
def sale(self, amount):
    self.balance += amount
    self.history.append(("sale", amount))
    return self.balance

@manager.assign("purchase")
def purchase(self, amount):
    self.balance -= amount
    self.history.append(("purchase", amount))
    return self.balance

@manager.assign("balance")
def balance(self):
    return self.balance

print(manager.execute("sale", 200))
print(manager.execute("purchase", 50))
print(manager.execute("balance"))
