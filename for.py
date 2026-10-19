for i in range(5):
    print("hello")

# i=0   print hello
# i=1   print hello
# i=2   print hello
# i=3   print hello
# i=4   print hello


for i in range(5):
    print(i)
    
# i=0   print 0
# i=1   print 1
# i=2   print 2
# i=3   print 3
# i=4   print 4


# 3+3+3+3+3=15
total = 0
for i in range(5):
    total = total + 3

# i=0   total=0+3=3
# i=1   total=3+3=6
# i=2   total=6+3=9
# i=3   total=9+3=12
# i=4   total=12+3=15

print(total)


# total=0+1+2+3+4=10
total = 0
for i in range(5):
    total = total + i

# # i=0   total=0+0=0
# # i=1   total=0+1=1
# # i=2   total=1+2=3
# # i=3   total=3+3=6
# # i=4   total=6+4=10
    
print("total=", total)
print("avg=", total/5)


total = 0
print("inputkan banyak angka: ", end=" ")
n = int(input())
for i in range(n):
    x = int(input())
    total = total + x
    
print(f"total = {total}")

# i=0   x=5     total=0+5=5
# i=1   x=1     total=5+1=6
# i=2   x=2     total=6+2=8
# i=3   x=3     total=8+3=11
# i=4   x=1     total=11+1=12



# range(end)
# range(start, end)
# range(start, end, step)

for i in range(3, 10, 2):
    print(i)


# 3
# 5
# 7
# 9





