class employee:
    company = 'capgemini'
    def __init__(self,eno,esal,ead):
        self.eno = eno
        self.esal =esal
        self.ead =ead
    def display(self):
        print(self.eno)    
        print(self.esal)
        print(self.ead)
    @ classmethod
    def companyname(cls):
        print(cls.company)


e =employee('z031012','34343','chennai')
e.display()
e.companyname()
