from tkinter import *
root = Tk()
root.geometry('400x400')
root.title("Multiplication Calculator")


def product():
    try:
        a = float(num1.get())
        b = float(num2.get())
        product = a*b
        r_label.config(text=f"The Product of {int(a)} and {int(b)} is {product}")
    except ValueError:
        product = "Please enter Valid numbers!"
        r_label.config(text=f"{product}")
        
r_label = Label(root, text="")

calculate = Button(root, text="Calculate", command=product)

l1 = Label(root, text="Enter number 1:")
num1 = Entry()
l2 = Label(root, text="Enter the number 2:")
num2 = Entry()

l1.pack()
num1.pack()
l2.pack()
num2.pack()
calculate.pack()
r_label.pack()

root.mainloop()

'''
a = int(input("Enter the first number: "))
b = int(input("Enter the second number: "))
print(f"product is {a*b}")'''