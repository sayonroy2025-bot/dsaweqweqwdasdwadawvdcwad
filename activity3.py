# take marks as input from user
print("Enter Marks obtained in 4 subjects: ")
math = int(input("Maths :"))
english = int(input("english :"))
science =int(input("science :"))
ICT =int(input("ICT :"))

#Let's calculate the percentage of marks
sum = math+english+science+ICT
print("sum of math,english,science and ICT", sum)

perc = (sum/400)*100

print(end="Percentage Mark =")
print(perc)