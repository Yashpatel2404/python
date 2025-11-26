class animal:
    def name(self, name):
        return ("this is " + name)


class dog(animal):
    def sounds(self, name="dog"):
        a = self.name(name)
        return a + (". dog is barking")
class cat(animal):    
    def sounds(self, name="cat"):
        a = self.name(name)
        return a+(". cat is speak meow")


b=dog()
print(b.sounds())
b=cat()
print(b.sounds())
