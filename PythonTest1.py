item = 'Banana'
Item = 'Apple'
item_name = 'Orange'

print(item, Item, item_name)
print("Hello World!")
print ('Hello ' + item)

integer = 2026
word = 'text'
isHappy = False
naughty_list = ['Luigi', 'Mario', 'Toad', 69]

print(integer, word, isHappy, naughty_list)

#Type Conversion

integer = 2021
name = 'Mario'
string_number = '22'

print(name + str(integer)) #converts integer into a string so it can be concatenated
#print(name + integer) won't work because you can only concatenate two strings together
print (10 + int(string_number)) #converts string_number string into integer

#Math

a = 10
b = 5

add = a + b
subtract = a - b
multiply = a * b
divide = a / b
power = a**b

print(add, subtract, multiply, divide, power)

#Conditional statements

age = 28
isMad = True

if age >= 19:
    print('You are old!')
elif age == 18:
    print('You are getting old!')
else:
    print('You are young!')

if isMad:
    print('You are mad!')
else:
    print('You are not mad!')


    #For Loops and range

for i in range(3):
     print('Hello', i)

     print(range(3))


for name in naughty_list:
    print(name)


    #While Loops

i = 0

while i < 5:
    i = i + 1
    print(i)


    #while True:
     #   user_input = input('Enter something >> ')
     #   if user_input == '0':
      #      print('We are done here.')
       #     break


        #Functions and code reuse

def say_hello(name):
    print('Hey there', name)

    say_hello('Mario')
    say_hello('Luigi')

def get_internet():
    pass

def run_game():
    pass


#Try and except block

number = input('Please provide a number >> ')

try: 
    print(10 + int(number))
except:
    print('That is not a valid number!')



