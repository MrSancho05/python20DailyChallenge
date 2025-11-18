# variables, data types, input/output, basic operators

# VARIABLES
x = 5
y = 'Smith'
print(x) 
print(y)

x = 4 # x is int type
x = 'Anna' # now x is str type
print(type(x))

x = int(3) # it will be 3
y = str(3) # it will be '3'
z = float(3) # it will be 3.0

print(x, y, z)

x = "John"
# is the same as
y = 'John'
print(x == y)

a = 4
A = 'Anna'
# A will not overwrite a


# VARIABLES NAMES

# A variable can have a short name (like x and y) or a more descriptive name (age, carname, total_volume).

# Rules for Python variables:

# A variable name must start with a letter or the underscore character
# A variable name cannot start with a number
# A variable name can only contain alpha-numeric characters and underscores (A-z, 0-9, and _ )
# Variable names are case-sensitive (age, Age and AGE are three different variables)
# A variable name cannot be any of the Python keywords.

# Legal variable names:
myvar = 1
my_var = 2
myVar = 3
_my_var = 4
MYVAR = 5
myvar2 = 6


# Illegal variable names:
# 2myvar = 1
# my-var = 2
# my var = 3
# if = 9

# Remember that variable names are case-sensitive


# Multi Words Variable Names
# Variable names with more than one word can be difficult to read.

# There are several techniques you can use to make them more readable:

# Camel case:
myVarName = 'Kim'

# Pascal case:


info = input()
print(f'{info}\n' * 3)


product = input('product: ')
price = int(input('price: '))
weight = int(input('weight: '))
money = int(input('money: '))
cost = price * weight
change = money - cost

print(f"""
Чек
{product} - {weight}кг - {price}руб/кг
Итого: {cost}руб
Внесено: {money}руб
Сдача: {change}руб""")