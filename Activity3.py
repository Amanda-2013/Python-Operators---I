# take marks as input from user
print("Enter Marks Obtained in 4 Subjects")
math = int(input("maths :"))
english = int(input("english :"))
science = int(input("science :"))
spanish= int(input("spanish :"))

#Let us calculate the percentage of marks
sum = math+english+science+spanish
print("sum of math,english,science and spanish")

perc = (sum/400)*100

print(end="Percentage Mark = ")
print(perc)