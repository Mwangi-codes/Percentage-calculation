#Take marks as input from user
print("Enter marks obtained in ten subjects")
math = int(input("Maths: "))
english = int(input("English: "))
kiswahili = int(input("Kiswahili: "))
science = int(input("Science: "))
socials = int(input("Socials: "))
cre = int(input("CRE: "))
pretech = int(input("Pre-tech: "))
agriculture = int(input("Agriculture: "))
arts = int(input("Arts: "))
french = int(input("French: "))

#Let's calculate the percentage of marks
sum = math + english + kiswahili + science + socials + cre + pretech + agriculture + arts + french
print("The sum of your marks is: ", sum)

perc = (sum/1000)*100

print(end= "Percentage mark = ")
print(perc)