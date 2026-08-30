class familymember:
    def __init__(self, eye_color,height):
        self.eye_color=eye_color
        self.height=height
    def show_traits(self):
        print("eye color:", self.eye_color)
        print("height:", self.height)

class kid(familymember):
    def __init__(self,name,age,eye_color,height):
        self.name=name
        self.age=age
        super().__init__(eye_color, height)

    def show_traits(self):
         print("name:", self.name)
         print("age:", self.age)
         super().show_traits()

    def favorite_hobby(self, hobby):
        print(self.name ,"loves", hobby)
child=kid("maya", 10, "brown",140)
child.show_traits
child.favorite_hobby("painting")
print("is kid part of the subclass or familiy member?", issubclass(kid, familymember))
