# first_input = input()
# second_input = input()
#
# print("First Input: " + first_input)
# print("Second Input: " + second_input);


# Area of a Triangle
# When the length of Sides are known i.e. a, b, c
# Semi Perimeter (s) = (a+b+c)/2
# Area of Triangle = square root of (s*(s-a)*(s-b)*(s-c))

# a = float(input("Enter first side: "))
# b = float(input("Enter second side: "))
# c = float(input("Enter third side: "))
#
# s = (a + b + c)/2
#
# area = (s*(s-a)*(s-b)*(s-c)) ** 0.5
#
# print("The area of the triangle is ", round(area,2));


# When the base and height are known i.e. b, h
# Area of Triangle = (b*h)/2

b = float(input("Enter base: "))
h = float(input("Enter height: "))

area =  0.5 * b * h

print("The area of the triangle is ", round(area,2));