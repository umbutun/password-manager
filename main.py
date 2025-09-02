from tkinter import *
from tkinter import messagebox
import random
import pyperclip
import json
# ---------------------------- FIND PASSWORD ------------------------------- #
def find_password():
    web_input = website_entry.get()
    try:
        with open("data.json", "r") as password_file:
            # Reading old data
            data = json.load(password_file)
        messagebox.showinfo(f"Found a match! {web_input}", f"Website: {web_input}\n"
                                                           f" Email: {data[web_input]["email"]}\n Password: {data[web_input]["password"]}")
    except KeyError:
        messagebox.showinfo("Match not found!", f"No details for the website: '{web_input}' exists.")
    except FileNotFoundError:
        messagebox.showinfo("Data File not found!", f"Data File not found!")

# ---------------------------- PASSWORD GENERATOR ------------------------------- #
def generate_password():
    password_entry.delete(0, END)
    letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
    numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
    symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

    nr_letters = random.randint(8, 10)
    nr_symbols = random.randint(2, 4)
    nr_numbers = random.randint(2, 4)

    password_letters = [random.choice(letters) for _ in range(nr_letters)]
    password_symbols = [random.choice(symbols) for _ in range(nr_symbols)]
    password_numbers = [random.choice(numbers) for _ in range(nr_numbers)]

    password_list = password_letters + password_symbols + password_numbers
    random.shuffle(password_list)

    password = "".join(password_list)
    pyperclip.copy(password)
    password_entry.insert(0, password)
# ---------------------------- SAVE PASSWORD ------------------------------- #
def save():
    web_input = website_entry.get()
    email_input = email_username_entry.get()
    password_input = password_entry.get()
    entry_dict ={
        web_input: {
            "email": email_input,
            "password": password_input,
        }
    }

    if len(web_input) == 0 or len(email_input) == 0 or len(password_input) == 0:
        input_list = [("Website",web_input,len(web_input)), ("Email",email_input,len(email_input)),
                      ("Password",password_input,len(password_input)) ]
        sorted_input_list = sorted(input_list, key=lambda entry: entry[2])
        messagebox.showinfo(title="Oops", message=f"{sorted_input_list[0][0]} cannot be empty.")
    else:
        is_ok = messagebox.askokcancel(title=f"{web_input}", message=f"Email: {email_input} "
                            f"\nPassword: {password_input} \nDo you want to save?")
        if is_ok:
            try:
                with open("data.json","r") as password_file:
                    # Reading old data
                    data =json.load(password_file)
            except FileNotFoundError:
                with open("data.json", "w") as password_file:
                    json.dump(entry_dict, password_file, indent=4)
            else:
                # Updating old data with new data
                data.update(entry_dict)

                with open("data.json", "w") as password_file:
                    # Saving updated data
                    json.dump(data, password_file, indent=4)
            finally:
                website_entry.delete(0, END)
                password_entry.delete(0, END)

# ---------------------------- UI SETUP ------------------------------- #

window = Tk()
window.title("Password Manager")
window.config(padx=50, pady=50)

canvas = Canvas(width=200, height=200, highlightthickness=0)
password_img = PhotoImage(file="logo.png")
canvas.create_image(100, 100, image=password_img)
canvas.grid(column=1, row=0)

# Labels
website_label = Label(text="Website:")
website_label.grid(column=0, row=1)
email_username_label = Label(text="Email/Username:")
email_username_label.grid(column=0, row=2)
password_label = Label(text="Password:")
password_label.grid(column=0, row=3)

# Entries
website_entry = Entry(width=20)
website_entry.grid(column=1, row=1)
website_entry.focus()
email_username_entry = Entry(width=35)
email_username_entry.insert(0, "umbutun@gmail.com")
email_username_entry.grid(column=1, row=2, columnspan=2)
password_entry = Entry(width=20)
password_entry.grid(column=1, row=3)

# Buttons
search_button = Button(text="Search", width= 10, command=find_password)
search_button.grid(column=2, row=1)

generate_password_button = Button(text="Generate Password", width=10, command=generate_password)
generate_password_button.grid(column=2, row=3)

add_button = Button(text="Add", width=33, command=save)
add_button.grid(column=1, row=4, columnspan=2)



window.mainloop()