from tkinter import *
from tkinter import messagebox

def login():
    if txt_user.get() == "admin" and txt_pass.get() == "123":
        root.destroy()

        from criminal import criminal
        new_root = Tk()
        app = criminal(new_root)
        new_root.mainloop()

    else:
        messagebox.showerror("Error", "Invalid Username or Password")

root = Tk()
root.title("Login")
root.geometry("400x250")

Label(root, text="Username").pack(pady=10)
txt_user = Entry(root)
txt_user.pack()

Label(root, text="Password").pack(pady=10)
txt_pass = Entry(root, show="*")
txt_pass.pack()

Button(root, text="Login", command=login).pack(pady=20)

root.mainloop()