# Class 1
class India():
    def Capital(self):
        print("New Belhi is the Capital of India")
        
    def Language(self):
        print("Hindi is the National Language of India")
        
    def type(self):
        print("India is a developing country")
        
# Class 2
class USA():
    def Capital(self):
        print("Washington D.C is the Capital of USA")
        
    def Language(self):
        print("English is the Primary Language of USA")
        
    def type(self):
        print("USA is a developed country")
        
# Object Creation
obj_india = India()
obj_usa = USA()

# Common Interface
for country in (obj_india, obj_usa):
    country.Capital()
    country.Language()
    country.type()