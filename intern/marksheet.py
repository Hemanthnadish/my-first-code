# input details
name = input("Enter Name: ")
dob = input("Enter DOB : ")
clas = input("Enter Class: ")
sec = input("Enter Section: ")

# marks
tam = int(input("Enter the Tamil mark: "))
eng = int(input("Enter the English mark: "))
maths = int(input("Enter the Maths mark: "))
com = int(input("Enter the Computer mark: "))
sci = int(input("Enter the Science mark: "))

total = tam + eng + maths + com + sci
avg = total / 5

# subject-wise result
result1 = "Pass" if tam >= 40 else "Fail"
result2 = "Pass" if eng >= 40 else "Fail"
result3 = "Pass" if maths >= 40 else "Fail"
result4 = "Pass" if com >= 40 else "Fail"
result5 = "Pass" if sci >= 40 else "Fail"

# output
print("\nMark Sheet")
print("Name :", name, "   DOB:", dob)
print("Class:", clas, "   Section:", sec)
print("---------------------------")
print("Subject      Marks   Result")
print("Tamil        ", tam, "   ", result1)
print("English      ", eng, "   ", result2)
print("Maths        ", maths, "   ", result3)
print("Computer     ", com, "   ", result4)
print("Science      ", sci, "   ", result5)
print("---------------------------")
print("Total        ", total)
print("Average      ", avg)

