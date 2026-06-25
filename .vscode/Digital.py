"""
##classes and objects
class Car: 
    def _init_(self,brand,color):
        self.brand = brand
        self.color =color

    def describe(self):
        return f"A{self.color} {self.brand}"  

m = Car("blue" , "mclaren")
j = Car("white", "jeep") 

print(m. describe())
print(j.describe())

##attributes

class Employee :
    company="tech comp"
    employeeCount="zero"
    
    def __init__(self, name,salary):
        self.name= name
        self.salary =salary
        Employee.employeeCount += 1


em = Employee("GRACE" , 10000)
ez = Employee("JAMIU", 20000)

print (em.company)
print(ez.company)

print(Employee.employeeCount)

##calling the methods
class Rectangle:
    def __init__(self, width, height):
        self.width =width
        self.height = height

    def perimeter(self):
        return 2*(self.width +self.height)


rect = Rectangle(4,6)

print(rect.area())
print(rect.perimeter())
        
r1 = Rectangle(3, 5)
r2 = Rectangle(7, 2)
##EACH CALL OPERATES ON THAT SPECIFIC OBJECTS DATA
print(r1.area())
print(r2.area())
"""
class person:
    population = 0
    def _init_(self, NAME, AGE):
        self.name = NAME
        self.age = AGE
        person.population +=1

    @classmethod
    def get_population(cls):
        return cls.population
    
    @classmethod
    def birth_age(cls, name, birth_year):
        import datetime
        age= datetime.date.year - birth_year
        return cls(name, age)
    
t = person("tunde", 90)
s = 




class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __str__(self):
        """Human-readable string — used by print()"""
        return f"Vector({self.x}, {self.y})"

    def __repr__(self):
        """Developer/debug representation"""
        return f"Vector(x={self.x}, y={self.y})"

    def __add__(self, other):
        """Enables v1 + v2"""
        return Vector(self.x + other.x, self.y + other.y)

    def __eq__(self, other):
        """Enables v1 == v2"""
        return self.x == other.x and self.y == other.y

    def __len__(self):
        """Enables len(v)"""
        import math
        return int(math.sqrt(self.x**2 + self.y**2))

    def __mul__(self, scalar):
        """Enables v * 3"""
        return Vector(self.x * scalar, self.y * scalar)
    
    