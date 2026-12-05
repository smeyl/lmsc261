import customtkinter as tk
from tkinter import filedialog
import requests

API_KEY = "aTHqcPDw"

found_cats = ""

shelters = {}


def get_cats():
    headers = {'Authorization': API_KEY}
    queries = {
        'limit': 250,
        'sort': '-animals.updatedDate',
        'include': 'orgs'
    }
    url = "https://api.rescuegroups.org/v5/public/animals/search/available/cats"

    try:
        response = requests.get(url, headers=headers, params=queries)
        data = response.json()

    except requests.exceptions.ConnectionError:
        return None

    cats = data.get('data')
    if cats is None:
        print(data)
        return None

    for item in data['included']:
        shelters[item['id']] = item['attributes']

    return cats


def process_data(cats, user_age, user_state):
    text = ""

    for c in cats:
        a = c.get('attributes')
        name = a.get('name')
        sex = a.get('sex')
        age = a.get('ageGroup')
        link = a.get('url')

        org_list = c['relationships']['orgs']['data']
        if len(org_list) == 0:
            continue
        shelter = shelters.get(org_list[0]['id'], {})
        shelter_name = shelter.get('name')
        place = shelter.get('citystate')
        state = shelter.get('state')

        age_match = user_age == 'Any' or user_age == age
        state_match = user_state == "" or user_state == state

        if (age_match and state_match):
            text += f"{name} ({sex}) - {age}\n"
            text += f"{shelter_name} - {place}\n"
            text += f"{link}\n"
            text += "----------\n"

    return text


def find_pressed():
    global found_cats

    cats = get_cats()
    if cats is None or len(cats) == 0:
        status_label.configure(text="could not load cats")
        return

    found_cats = process_data(cats, age_box.get(), state_entry.get())

    output_box.delete("1.0", "end")
    if found_cats == "":
        output_box.insert("1.0", "no cats found, try loosening your picks")
        status_label.configure(text="0 cats found")
    else:
        output_box.insert("1.0", found_cats)
        status_label.configure(text="cats found!")


def save_pressed():
    if found_cats == "":
        status_label.configure(text="find some cats first")
        return

    path = filedialog.asksaveasfilename(defaultextension=".txt")
    if path == "":
        return

    file = open(path, "w")
    file.write(found_cats)
    file.close()
    status_label.configure(text="saved!")


root = tk.CTk()
root.geometry("600x600")
root.columnconfigure((0, 1), weight=1)

state_entry = tk.CTkEntry(root, placeholder_text="State in capitals, like MA")
state_entry.grid(column=0, row=0, sticky='ew', padx=10, pady=10)

age_box = tk.CTkComboBox(root, values=['Any', 'Baby', 'Young', 'Adult', 'Senior'])
age_box.grid(column=1, row=0, sticky='ew', padx=(0, 10), pady=10)

find_button = tk.CTkButton(root, text="Find my cat", command=find_pressed)
find_button.grid(column=0, row=1, sticky='ew', padx=10, columnspan=2)

output_box = tk.CTkTextbox(root, height=400)
output_box.grid(column=0, row=2, sticky='ew', padx=10, pady=10, columnspan=2)

status_label = tk.CTkLabel(root, text="")
status_label.grid(column=0, row=3, sticky='w', padx=10)

save_button = tk.CTkButton(root, text="Save to file", command=save_pressed)
save_button.grid(column=1, row=3, sticky='ew', padx=(0, 10), pady=10)

root.mainloop()
