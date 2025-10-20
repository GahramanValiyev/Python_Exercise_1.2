def root (a,b,c):
    delta = (b*b - 4*a*c)
    if (delta < 0):
        print ("Reel root not found ")
        return
    
    x1 = (-b - delta**0.5)/2*a
    x2 = (-b + delta**0.5)/2*a
    
    return (x1, x2)
   
a = int(input("a: "))
b = int(input("b: "))
c = int(input("c: "))

result = root (a.b.c)

print (result)






































def factoriel (number):
    factoriel =  1
    for i in range (1, number + 1):
        factoriel *= i
    
    return factoriel

count = int(input("Enter the count: "))

a =factoriel(count)
print(a)