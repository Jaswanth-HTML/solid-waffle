from tkinter import *
from datetime import date

root = Tk()
root.title("Age Calculator")
root.geometry("400x300")

title = Label(root, text="AGE CALCULATOR", fg="white", bg="#072F5F", height=1, width=300)
year_lbl = Label(root, text="Year You Were Born", fg="white", bg="#1774E7", height=1, width=300)
year_entry = Entry(root)

def display():
    val = year_entry.get()
    current_year = date.today().year

    try:
        year = int(val)
        age_displayer.delete("1.0", END)

        if year > current_year:
            age_displayer.insert(END, "Please enter a valid year!")
        elif year < (current_year - 120):
            age_displayer.insert(END, "Year is more than 120 years ago!")
        else:
            age = current_year - year
            message = f"Born: {year}. After the current year your age is {age}"
            age_displayer.insert(END, message)
    except ValueError:
        age_displayer.delete('1.0', END)
        age_displayer.insert(END, "Please enter a numeric year!")

btn = Button(root, text="CHECK AGE", fg="white", bg="#072F5F", height=1, command=display)
age_displayer = Text(root, height=2, width=40)

title.pack()
year_lbl.pack()
year_entry.pack()
btn.pack()
age_displayer.pack()

root.mainloop()