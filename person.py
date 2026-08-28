class person:
    def __init__(self, firstname="J.", lastname="Doe"):
        self.firstname = firstname
        self.lastname = lastname
    def getName(self):
        self.firstname, self.lastname = input("Hello, what is your full name? ").split();
    def setfirstname(self, firstname):
        self.firstname = firstname
    def setlastname(self, lastname):
        self.lastname = lastname
