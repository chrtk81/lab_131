import math

class Figure:
    def area(self):
        pass
    def perimeter(self):
        pass

class Triangle(Figure):
    def __init__(self, a, b, c):
        self.a = a
        self.b = b
        self.c = c
    def perimeter(self):
        return self.a + self.b + self.c
    def area(self):
        if self.a + self.b <= self.c or self.a + self.c <= self.b or self.b + self.c <= self.a:
            return 0
        p = self.perimeter() / 2
        return math.sqrt(p * (p - self.a) * (p - self.b) * (p - self.c))

class Rectangle(Figure):
    def __init__(self, a, b):
        self.a = a
        self.b = b
    def perimeter(self):
        return 2 * (self.a + self.b)
    def area(self):
        return self.a * self.b

class Trapeze(Figure):
    def __init__(self, a, b, c, d):
        self.a = a
        self.b = b
        self.c = c
        self.d = d
    def perimeter(self):
        return self.a + self.b + self.c + self.d
    def area(self):
        diff = abs(self.a - self.b)
        if diff == 0:
            return 0
        x = (self.c**2 - self.d**2 + diff**2) / (2 * diff)
        value = self.c**2 - x**2
        if value < 0:
            return 0
        h = math.sqrt(value)
        return (self.a + self.b) * h / 2

class Parallelogram(Figure):
    def __init__(self, a, b, h):
        self.a = a
        self.b = b
        self.h = h
    def perimeter(self):
        return 2 * (self.a + self.b)
    def area(self):
        return self.a * self.h

class Circle(Figure):
    def __init__(self, r):
        self.r = r
    def perimeter(self):
        return 2 * math.pi * self.r
    def area(self):
        return math.pi * self.r ** 2

figures = []

with open("input01.txt", "r", encoding="utf-8") as file:
    for line in file:
        data = line.split()
        figure_type = data[0]
        nums = list(map(float, data[1:]))
        if figure_type == "Triangle":
            figures.append(Triangle(*nums))
        elif figure_type == "Rectangle":
            figures.append(Rectangle(*nums))
        elif figure_type == "Trapeze":
            figures.append(Trapeze(*nums))
        elif figure_type == "Parallelogram":
            figures.append(Parallelogram(*nums))
        elif figure_type == "Circle":
            figures.append(Circle(*nums))

max_area_figure = max(figures, key=lambda x: x.area())
max_perimeter_figure = max(figures, key=lambda x: x.perimeter())

print("Найбільша площа:", round(max_area_figure.area(), 2))
print("Найбільший периметр:", round(max_perimeter_figure.perimeter(), 2))

with open("output01.txt", "w", encoding="utf-8") as file:
    file.write("Найбільша площа: " + type(max_area_figure).__name__ +
               " = " + str(round(max_area_figure.area(), 2)) + "\n")
    file.write("Найбільший периметр: " + type(max_perimeter_figure).__name__ +
               " = " + str(round(max_perimeter_figure.perimeter(), 2)))

figures = []

with open("input02.txt", "r", encoding="utf-8") as file:
    for line in file:
        data = line.split()
        figure_type = data[0]
        nums = list(map(float, data[1:]))
        if figure_type == "Triangle":
            figures.append(Triangle(*nums))
        elif figure_type == "Rectangle":
            figures.append(Rectangle(*nums))
        elif figure_type == "Trapeze":
            figures.append(Trapeze(*nums))
        elif figure_type == "Parallelogram":
            figures.append(Parallelogram(*nums))
        elif figure_type == "Circle":
            figures.append(Circle(*nums))

max_area_figure = max(figures, key=lambda x: x.area())
max_perimeter_figure = max(figures, key=lambda x: x.perimeter())

print("Найбільша площа:", round(max_area_figure.area(), 2))
print("Найбільший периметр:", round(max_perimeter_figure.perimeter(), 2))

with open("output02.txt", "w", encoding="utf-8") as file:
    file.write("Найбільша площа: " + type(max_area_figure).__name__ +
               " = " + str(round(max_area_figure.area(), 2)) + "\n")
    file.write("Найбільший периметр: " + type(max_perimeter_figure).__name__ +
               " = " + str(round(max_perimeter_figure.perimeter(), 2)))

figures = []

with open("input03.txt", "r", encoding="utf-8") as file:
    for line in file:
        data = line.split()
        figure_type = data[0]
        nums = list(map(float, data[1:]))
        if figure_type == "Triangle":
            figures.append(Triangle(*nums))
        elif figure_type == "Rectangle":
            figures.append(Rectangle(*nums))
        elif figure_type == "Trapeze":
            figures.append(Trapeze(*nums))
        elif figure_type == "Parallelogram":
            figures.append(Parallelogram(*nums))
        elif figure_type == "Circle":
            figures.append(Circle(*nums))

max_area_figure = max(figures, key=lambda x: x.area())
max_perimeter_figure = max(figures, key=lambda x: x.perimeter())

print("Найбільша площа:", round(max_area_figure.area(), 2))
print("Найбільший периметр:", round(max_perimeter_figure.perimeter(), 2))

with open("output03.txt", "w", encoding="utf-8") as file:
    file.write("Найбільша площа: " + type(max_area_figure).__name__ +
               " = " + str(round(max_area_figure.area(), 2)) + "\n")
    file.write("Найбільший периметр: " + type(max_perimeter_figure).__name__ +
               " = " + str(round(max_perimeter_figure.perimeter(), 2)))

