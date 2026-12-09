n=int(input("Enter the n:"))
# Division modulus for 100
c100=n//100
n=n%100

c50=n//50
n=n%50

c20=n//20
n=n%20

c10=n//10
n=n%10

c5=n//5
n=n%5

c2=n//2
n=n%2

c1=n
total_notes=c1+c2+c5+c10+c20+c50+c100
print(total_notes)