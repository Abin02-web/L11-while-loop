num=int(input("Enter a number here: "))
pow=len(str(num))
sum=0
temp=num

while temp>0:
    digit = temp%10
    #print(digit)
    sum += digit**pow
    #print(sum)
    temp //= 10
    #print(temp)

if num == sum:
    print(f"{num} is an Armstrong number")

else:
     print(f"{num} is not an Armstrong number")