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
tam_res = "Pass" if tam >= 40 else "Fail"
eng_res = "Pass" if eng >= 40 else "Fail"
maths_res = "Pass" if maths >= 40 else "Fail"
com_res = "Pass" if com >= 40 else "Fail"
sci_res = "Pass" if sci >= 40 else "Fail"
if tam >= 40 and eng >= 40 and maths >= 40 and com >= 40 and sci >= 40:
    result = "PASS"
else:
    result = "FAIL"

# output
print("\nMark Sheet")
print("Name :", name)
print("DOB  :", dob)
print("Class:", clas, "   Section:", sec)
print("---------------------------")
print("Subject      Marks   Result")
print("Tamil        ", tam, "   ", tam_res)
print("English      ", eng, "   ", eng_res)
print("Maths        ", maths, "   ", maths_res)
print("Computer     ", com, "   ", com_res)
print("Science      ", sci, "   ", sci_res)
print("---------------------------")
print("Total        ", total)
print("Average      ", avg)
print("Overall      ", result)
