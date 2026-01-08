greeting = "Good Morning"
a = 4
if a> 2:
    print("Condition matches")
    print("second line")
else:
    print("condition do not match")
print("if else condition code is completed")

#for loop
obje = [1, 2, 3, 5, 7, 9]
for i in obje:
    print(i*2)

# sum of first natural numbers 1+2+3+4+5=15
summation =0
for o in range(1, 6): #range (i, o ) -> i to o-1
    summation = summation + o
    print(summation)

print("***********************")
for p in range(1, 10, 5):
    print(p)
    print("*********skipping first index**********")
for r in range(10):
    print(r)
