class Parrot:
    species="bird"
    def __init__(self,name,age):
        self.name=name
        self.age=age
yea=Parrot("yea",14)
bla=Parrot("bla",12)
print("yea is a {} ".format(yea.species))
print("bla is a {}".format(bla.species))
print("{} is {} years old".format (yea.name, yea.age))
print("{} is {} years old".format(bla.name,bla.age))


