
class circle:
    def __init__(self, radius):
        self.radius = radius
        
    def area(self):
        print("area of circle:",3.14*self.radius*self.radius)
         
    def circumference(self):
        print("circumference of circle",2*3.14*self.radius)
    
    def perimeter(self):
        print("perimeter of circle",2*self.radius)
a=float(input("enter the radius:"))
c=circle(a)
c.area()        
c.circumference()
c.perimeter()




        
         
        
        

    
    
    
