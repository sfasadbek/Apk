import datetime
import json
import os

def login():
    print("--- DAVOMAT TIZIMI ---")
    user = input("Login: ")
    password = input("Parol: ")
    
    if user == "admin" and password == "123":
        admin_panel()
    elif user == "ishchi1" and password == "111":
        ishchi_paneli("Ishchi 1")
    else:
        print("Xato!")

def ishchi_paneli(ism):
    print(f"\nXush kelibsiz, {ism}!")
    input("Ishga kelganingizni tasdiqlash uchun 'Enter'ni bosing...")
    
    vaqt = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    malumot = {"ism": ism, "vaqt": vaqt}
    
    with open("bazacha.json", "a") as f:
        f.write(json.dumps(malumot) + "\n")
    
    print(f"Muvaffaqiyatli saqlandi! Vaqt: {vaqt}")

def admin_panel():
    print("\n--- ADMIN PANEL (Barcha davomatlar) ---")
    if os.path.exists("bazacha.json"):
        with open("bazacha.json", "r") as f:
            for line in f:
                d = json.loads(line)
                print(f"Ishchi: {d['ism']} | Vaqt: {d['vaqt']}")
    else:
        print("Hozircha hech kim kelmagan.")

login()
