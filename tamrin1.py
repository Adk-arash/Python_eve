# first_name = input("please enter your first name :")
# last_name = input("please enter your last name :")
# age = int(input("please enter your age :"))

# print (f" I am {first_name} {last_name} and i am {age +10} years old ." )




# name = (input("please enter your name :"))
# middel = len(name) //2
# print (name[middel])


# a = "international"
# aval = 0
# middel = len(a) // 2
# end = len(a) - 1

# print (a[aval] , a[middel] , a[end])
# print ( a[0] , a[middel] , a[end])



# str1 = "Python"
# str2 = "programing"

# middel = len(str1) // 2
# slic_aval = str1[ : middel]
# slic_akhar = str1[middel : ]
# print ( slic_aval + str2 + slic_akhar )



# first_name = input("please enter your first name :")
# last_name = input("please enter your last name :")
# age = int(input("please enter your age :"))

# info = []

# info.append(first_name)
# info.append(last_name)
# info.append(age)

# print(info)



# list1 = [1,5,50,3,8,90]
# index = list1.index(8)
# list1[index] = 80
# print (list1)


# number = input("Enter number: ")

# number = number.replace('0','۰')
# number = number.replace('1','۱')
# number = number.replace('2','۲')
# number = number.replace('3','۳')
# number = number.replace('4','۴')
# number = number.replace('5','۵')
# number = number.replace('6','۶')
# number = number.replace('7','۷')
# number = number.replace('8','۸')
# number = number.replace('9','۹')

# print(number)






# username = "arash"
# password = "arash123"
# username1 = input("please enter your username : ")
# password1 = input("please enter your password : ")
# if username == username1 and password==password1 :
#     print("welcome")
# elif username != username1 and password == password1 :
#     print ("یوزر نیم اشتباه است ")
# elif password!=password1 and username == username1 :
#     print ("پسورد اشتباه است")
# else :
#     print (" پسورد و یوزر نیم اشتباه است")



# grade = input("please enter  your grade (a-b-c-f): ")
# if grade == "a" or grade == "A": 
#     print("scorae (17 , 20]")
# elif grade == "b" or grade == "B" :
#     print("score (14 , 17]")
# elif grade == "c" or grade == "C" :
#     print("score [10 , 14]")
# elif grade == "f" or grade == "F" :
#     print("score (0 , 10)")






# number = int(input("enter number"))
# gam = 0
# for i in range (number+1):
#     gam = gam+i
# print(gam)





# num1 = int(input("please enter your number : "))
# small = num1
# big = num1

# for i in range(4):
#     num = int(input("please enter your number : "))

#     if num < small:
#         small = num

#     if num > big:
#         big = num

# print("small = ", small)
# print("big = ", big)





# num = int(input("Enter number: "))
# sum = 0

# for i in range(1, num):
#     if num % i == 0:
#         sum += i

# if sum == num:
#     print("Perfect Number")
# else:
#     print("Not Perfect Number")




# colors = ["crimson", "blue", "yellow", "blue", "green"]

# reverse = []

# for i in range(len(colors)-1, -1, -1):
#     reverse.append(colors[i])

# print(reverse)




#                                                           555555




# num = int(input( "please  enter your number: "))
# for i in range (num):
#     for j in range (num):
#         print ("*" , end ='  ' )
#     print ()



# num = int(input( "please  enter your number: "))
# for i in range (num):
#     for j in range (i):
#         print ("*" , end ='  ' )
#     print ()





# num = int(input("enter your number :"))
# for i in range (num+1):
#     for j in range (num-i):
#         print(" " , end = " ")
#     for f in range (i):
#         print("*" , end =" ")
#     print()



# for i in range(1, 10):
#     for j in range(1, 10):
#         print(i * j, end="  ")
#     print()


# a = int(input("Enter first number: "))
# b = int(input("Enter second number: "))

# prime_numbers = []

# for i in range(a + 1, b):
#     count = 0

#     for j in range(1, i + 1):
#         if i % j == 0:
#             count += 1

#     if count == 2:
#         prime_numbers.append(i)

# print(prime_numbers)








# num = int ( input ( "please enter your number : "))
# fact = 1
# i = 1
# while i <= num :
#     fact *= i
#     i += 1
# print ( f" {num}! = {fact}")



# num = int ( input ( "please enter your number : "))

# flag = 0
# i = 2
# while i < num :
#     if num % i == 0:
#         flag += 1
#     i += 1
# if flag == 0 : 
#     print ( f" {num} is  prime")
# else : 
#     print(f" {num} is not prime")



# numbers = []

# while len(numbers) < 10:
#     numbers.append(num)
#     num = int(input("please enter a number : "))

# print(numbers)



# num = int(input("Enter number: "))

# i = 1
# sum = 0

# while i < num:
#     if num % i == 0:
#         sum += i

#     i += 1

# if sum == num and num > 0:
#     print("Perfect Number")
# else:
#     print("Not Perfect Number")





# n = int(input("Enter a number: "))

# a = 0
# b = 1

# for i in range(n):
#     print(a, end=" ")

#     c = a + b
#     a = b
#     b = c