numbers=[]
struserint=(input("Enter a number."))
intuserint=int(struserint)
x=0
y=0
a=1
b=0
abc=True


length=len(struserint)


while y<length:
    numbers.append(int(struserint[y]))
    y=y+1




for i in numbers:
    
    x=numbers[-a]

    #print(i)
    #print(x)
    #print(a)
    if x!=i:
        print("No, this number is not a palindrome")
        abc=False
        break
    a=a+1

if abc==True:
    print("This number is a palindrome")