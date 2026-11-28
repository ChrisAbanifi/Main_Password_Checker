
import tkinter as tk
from password_logic import calculate_score, get_strength


def main():

    def check_password(*args):
        password = password_var.get()

        if not password:
            score_label.config(text="")
            result_label.config(text="")
            return

        score = calculate_score(password)
        strength = get_strength(score)

        score_label.config(
            text=f"Password Score: {score}/6"
        )

        if strength == "Weak":
            result_label.config(
                text="Password Strength: Weak",
                fg="red"
            )

        elif strength == "Medium":
            result_label.config(
                text="Password Strength: Medium",
                fg="orange"
            )

        else:
            result_label.config(
                text="Password Strength: Strong",
                fg="green"
            )

    def toggle_password():
        if show_password.get():
            password_entry.config(show="")
        else:
            password_entry.config(show="*")

    def clear_fields():
        password_entry.delete(0, tk.END)
        show_password.set(False)
        password_entry.config(show="*")
        score_label.config(text="")
        result_label.config(text="")

    root = tk.Tk()
    root.title("Password Strength Checker")
    root.geometry("450x480")
    root.resizable(False, False)
    root.configure(bg="#f2f4f7")

    heading = tk.Label(
        root,
        text="Password Strength Checker",
        font=("Arial", 20, "bold"),
        bg="#f2f4f7",
        fg="#222222"
    )
    heading.pack(pady=25)

    instruction = tk.Label(
        root,
        text="Enter your password below to check its strength",
        font=("Arial", 10),
        bg="#f2f4f7"
    )
    instruction.pack(pady=5)

    password_var = tk.StringVar()

    password_entry = tk.Entry(
        root,
        width=32,
        font=("Arial", 13),
        show="*",
        textvariable=password_var,
        relief="solid",
        bd=1
    )
    password_entry.pack(pady=15)

    password_var.trace_add(
        "write",
        check_password
    )

    show_password = tk.BooleanVar(value=False)

    show_checkbox = tk.Checkbutton(
        root,
        text="Show password",
        variable=show_password,
        command=toggle_password,
        bg="#f2f4f7",
        font=("Arial", 10)
    )
    show_checkbox.pack()

    check_button = tk.Button(
        root,
        text="Check Password",
        command=check_password,
        font=("Arial", 11, "bold"),
        bg="#2563eb",
        fg="white",
        activebackground="#1d4ed8",
        activeforeground="white",
        width=20,
        pady=7,
        relief="flat"
    )
    check_button.pack(pady=18)

    score_label = tk.Label(
        root,
        text="",
        font=("Arial", 13, "bold"),
        bg="#f2f4f7"
    )
    score_label.pack(pady=5)

    result_label = tk.Label(
        root,
        text="",
        font=("Arial", 15, "bold"),
        bg="#f2f4f7"
    )
    result_label.pack(pady=10)

    clear_button = tk.Button(
        root,
        text="Clear",
        command=clear_fields,
        font=("Arial", 10),
        width=12,
        pady=5
    )
    clear_button.pack(pady=10)

    root.mainloop()


if __name__ == "__main__":
    main()
