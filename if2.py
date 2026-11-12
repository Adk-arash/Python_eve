# grade = input("please enter  your grade (a-b-c-f): ")
# if grade == "a" or grade == "A": 
#     print("scorae (17 , 20]")
# elif grade == "b" or grade == "B" :
#     print("score (14 , 17]")
# elif grade == "c" or grade == "C" :
#     print("score [10 , 14]")
# elif grade == "f" or grade == "F" :
#     print("score (0 , 10)")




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






# num = int(input("enter your number : "))
# sum = 00

# for i in range(1, num):
#     if num % i == 0:
#         sum += i

# if sum == num :
#     print("adad kamel ast")
# else:
#     print("adad kamel nist")




color = [ 'red' , 'blue' , 'green' , 'yelow']
reverse = []
for i in range (len(color)-1 , -1 ,-1) :
    reverse.append(color[i])
print(reverse)
