
sub1 = float(input("Enter marks of subject 1: "))
sub2 = float(input("Enter marks of subject 2: "))
sub3 = float(input("Enter marks of subject 3: "))

average = (sub1 + sub2 + sub3) / 3
print("Average marks =", average)

if average >= 90 and average <= 100:
    print("Grade = A")

elif average >= 80:
    print("Grade = B")

elif average >= 70:
    print("Grade = C")

elif average >= 60:
    print("Grade = D")

elif average >= 0:
    print("Grade = F")

else:
    print("Invalid marks")
