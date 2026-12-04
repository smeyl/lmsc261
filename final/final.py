import customtkinter as tk
from tkinter import filedialog
import requests
import json

API_KEY = ""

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

#UI

root = tk.CTk()
root.geometry("620x620")

def find_pressed():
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

    for m in found:
        print(m['cat']['name'], m['score'])
    status_label.configure(text=f"{len(found)} cats found")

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

root.mainloop()