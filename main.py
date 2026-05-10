
class Tech:
    def __init__(self, name, price):
        self.battery = 100
        self.name = name
        self.price = price
    def energy(self):
        print('Споживає енергію')

    def hi(self):
        print('Я якийсь пристрій')



class Pc(Tech):
    def __init__(self):
        super().__init__(name='Персональний комп',price='Я коштую 25000 грн')

    def hi(self):
        print('Я персональний комп')

class Price:
    def price(self):
        print('Я коштую 25000')





t = Tech('Техніка', price=25000)
pc = Pc()
p = Price()


t.hi()
pc.hi()
p.price()


