integar_variable = 10
print(type(integar_variable))

decimal_number = 1.30
print(decimal_number)
print(type(decimal_number))

my_name = "Sohaib-Ur-Rehman"
print(type(my_name))

store_false_value = False
store_true_value = True
print(type(store_false_value))
print(type(store_true_value))

add = 2+2
print(add)
num1 = 4
numb2 = 5
print(num1+numb2)

str1 = "Soh"
str2= "aib"
print(str1+str2)

number_as_string = "3000"
print(type(number_as_string))
pure_number = int(number_as_string)
print(type(pure_number))

checking_data_type = "Practice makes a man perfect!"
print(type(checking_data_type))

number = 3
string = "string multiply by number!"

result = number * string
print(result)

diff_data_types_list = ["123",393,False]
first_value = diff_data_types_list[0]
second_value = diff_data_types_list[1]
print(first_value)
print(second_value)

person = {
    "name" : "Sohaib",
    "age" : 20
}
print(person)

number1 = 24
number2 = 22
equal = (number1 == number2)
print("Both are equal?",equal)

list = ["item",123,False,["hello"]]
for item in list:
    print(item,"is of type",type(item))