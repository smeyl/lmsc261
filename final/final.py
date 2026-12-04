import customtkinter as tk
from tkinter import filedialog
import requests
import json

API_KEY = ""

matches = []

def load_cats_from_file(filename="cats.json"):
    try:
        data_json = open(filename)
        data_dict = json.load(data_json)
        data_json.close()
        return data_dict

    except FileNotFoundError:
        return None

def find_matches(cats, max_fee, want_age, need_kids):
    found = []

    for cat in cats:
        if cat.get('fee') > max_fee:
            continue
        if need_kids and not cat.get('good_with_kids'):
            continue

        score = 0

        if want_age == 'Any' or cat.get('age_group') == want_age:
            score += 100

        if score > 0:
            found.append({'cat': cat, 'score': score})

    return sorted(found, key=lambda m: m['score'], reverse=True)

def make_text(found):
    text = ""
    for m in found:
        cat = m['cat']
        text += f"{cat['name']}  ({m['score']}% match)\n"
        text += f"{cat['age_group']}, {cat['color']}\n"
        text += f"{cat['shelter']}  -  fee ${cat['fee']}\n"
        text += f"\"{cat['bio']}\"\n"
        text += "----------------------\n"
    return text

def save_pressed():
    if len(matches) == 0:
        status_label.configure(text="find some cats before saving")
        return

    path = filedialog.asksaveasfilename(defaultextension=".txt", initialfile="my_cat_shortlist")
    if path == "":
        return

    file = open(path, "w")
    file.write("MY CAT SHORTLIST\n\n")
    file.write(make_text(matches))
    file.close()
    status_label.configure(text="shortlist saved!")

#UI___________________________________________________

root = tk.CTk()
root.geometry("620x620")

def find_pressed():
    global matches

    try:
        max_fee = int(fee_entry.get())
    except ValueError:
        status_label.configure(text="budget has to be a number")
        return

    cats = load_cats_from_file()
    if cats is None:
        status_label.configure(text="cats.json not found")
        return

    found = find_matches(cats, max_fee, age_box.get(), kids_check.get() == 1)
    matches = found

    output_box.delete("1.0", "end")
    if len(found) == 0:
        output_box.insert("1.0", "no cats found, try loosening your picks :(")
        status_label.configure(text="0 cats found")
        return

    output_box.insert("1.0", make_text(found))
    status_label.configure(text=f"{len(found)} cats are waiting for you!")


find_button = tk.CTkButton(root, text="Find my cat", command=find_pressed)
find_button.grid(column=0, row=0)

status_label = tk.CTkLabel(root, text="")
status_label.grid(column=0, row=1)

fee_entry = tk.CTkEntry(root, placeholder_text="Max adoption fee ($)")
fee_entry.grid(column=0, row=2)

age_box = tk.CTkComboBox(root, values=['Any', 'Baby', 'Young', 'Adult', 'Senior'])
age_box.grid(column=0, row=3)

kids_check = tk.CTkCheckBox(root, text="Good with kids")
kids_check.grid(column=0, row=4)

output_box = tk.CTkTextbox(root, height=260)
output_box.grid(column=0, row=5)

save_button = tk.CTkButton(root, text="Save shortlist", command=save_pressed)
save_button.grid(column=0, row=6)

root.mainloop()