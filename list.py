# a = eval(input("Enter the list:- "))
# list = [a]
# print(list)
# type(list)


# a = list(range(0, 10, 2,))
# print(a)
# print(type(a))


#Split function
# s="Lesrn python is very very easy !!!"
# a=s.split()
# print(a)
# print(type(a))

# n=[32, 33, [55, 66, 77, 88, 99, 00, 'y']]
# print(n)
# print(n[0])
# print(n[1])
# print(n[2])
# print(n[2][0])
# print(n[2][1])
 
#matrix
n=[[11, 22, 33],[40, 44, 56],[70, 77, 79]]
print(n)
print("Elements by Row wise:")
for i in n:
    print(n)
print("Elements by matris style:")
for i in range(len(n)):
    for j in range(len(n[i])):
        print(n[i][j],end='')
        print()

    