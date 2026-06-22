from tkinter import *
from tkinter import messagebox

# ================= FUNCTIONS =================

def calculate_profit():
    try:
        sales = float(sales_entry.get())
        expenses = float(expense_entry.get())

        profit = sales - expenses

        if profit > 0:
            result_label.config(text=f"Profit: Le {profit:.2f}")
        elif profit < 0:
            result_label.config(text=f"Loss: Le {abs(profit):.2f}")
        else:
            result_label.config(text="Break Even")

    except ValueError:
        messagebox.showerror("Error", "Please enter valid numbers")


def save_record():
    try:
        business = business_entry.get()
        sales = sales_entry.get()
        expenses = expense_entry.get()

        if business == "" or sales == "" or expenses == "":
            messagebox.showwarning("Warning", "Fill all fields")
            return

        with open("records.txt", "a") as file:
            file.write(f"Business: {business}, Sales: {sales}, Expenses: {expenses}\n")

        messagebox.showinfo("Success", "Record saved successfully!")

    except Exception as e:
        messagebox.showerror("Error", str(e))


def view_records():
    try:
        with open("records.txt", "r") as file:
            data = file.read()

        record_window = Toplevel(root)
        record_window.title("Saved Records")
        record_window.geometry("600x400")

        text_area = Text(record_window)
        text_area.pack(fill="both", expand=True)

        text_area.insert(END, data)

    except FileNotFoundError:
        messagebox.showinfo("Records", "No records found.")


def clear_fields():
    business_entry.delete(0, END)
    sales_entry.delete(0, END)
    expense_entry.delete(0, END)
    result_label.config(text="")


# ================= GUI WINDOW =================

root = Tk()
root.title("Sales and Expense Tracker System")
root.geometry("500x450")
root.resizable(False, False)

title_label = Label(
    root,
    text="Sales and Expense Tracker System",
    font=("Arial", 16, "bold")
)
title_label.pack(pady=10)

# Business Name
Label(root, text="Business Name").pack()
business_entry = Entry(root, width=40)
business_entry.pack(pady=5)

# Sales
Label(root, text="Total Sales (Le)").pack()
sales_entry = Entry(root, width=40)
sales_entry.pack(pady=5)

# Expenses
Label(root, text="Total Expenses (Le)").pack()
expense_entry = Entry(root, width=40)
expense_entry.pack(pady=5)

# Buttons
Button(
    root,
    text="Calculate Profit/Loss",
    command=calculate_profit,
    width=25
).pack(pady=5)

Button(
    root,
    text="Save Record",
    command=save_record,
    width=25
).pack(pady=5)

Button(
    root,
    text="View Records",
    command=view_records,
    width=25
).pack(pady=5)

Button(
    root,
    text="Clear",
    command=clear_fields,
    width=25
).pack(pady=5)

Button(
    root,
    text="Exit",
    command=root.quit,
    width=25
).pack(pady=5)

# Result Display
result_label = Label(
    root,
    text="",
    font=("Arial", 12, "bold")
)
result_label.pack(pady=20)

root.mainloop()