class cse:
    def mech(self, r):
        area = 3.14 * r * r
        print("Area of Circle:", area)

radius = float(input("Enter radius of the circle: "))
obj = cse()
obj.mech(radius)
