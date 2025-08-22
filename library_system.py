import tkinter as tk
from tkinter import messagebox
import mysql.connector
import hashlib

# Database connection
def connect_db():
    return mysql.connector.connect(
        host="localhost",
        user="root",              # <-- your mysql username
        password="Satya@266", # <-- your mysql password
        database="library_db"
    )

# Password hashing function
def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

# Main Application class
class LibraryApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Library Management System")
        self.geometry("400x350")
        self.resizable(False, False)

        # Create frames
        self.frames = {}
        for F in (LoginFrame, RegisterFrame, LibraryFrame):
            page_name = F.__name__
            frame = F(parent=self, controller=self)
            self.frames[page_name] = frame
            frame.grid(row=0, column=0, sticky="nsew")

        self.show_frame("LoginFrame")

    def show_frame(self, page_name):
        frame = self.frames[page_name]
        frame.tkraise()


class LoginFrame(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller
        self.configure(bg="lightgray")

        tk.Label(self, text="Login", font=("Arial", 18, "bold"), bg="lightgray").pack(pady=20)

        tk.Label(self, text="Username:", bg="lightgray").pack()
        self.username_entry = tk.Entry(self)
        self.username_entry.pack()

        tk.Label(self, text="Password:", bg="lightgray").pack()
        self.password_entry = tk.Entry(self, show="*")
        self.password_entry.pack()

        tk.Button(self, text="Login", width=15, command=self.login_user).pack(pady=10)
        tk.Button(self, text="Register", width=15, command=lambda: controller.show_frame("RegisterFrame")).pack()
        tk.Button(self, text="Exit", width=15, command=controller.destroy).pack(pady=10)

    def login_user(self):
        username = self.username_entry.get().strip()
        password = self.password_entry.get()
        if not username or not password:
            messagebox.showwarning("Input Error", "Please enter both username and password.")
            return

        hashed_pw = hash_password(password)

        try:
            db = connect_db()
            cursor = db.cursor()
            cursor.execute("SELECT password FROM users WHERE username=%s", (username,))
            result = cursor.fetchone()
            db.close()

            if result and result[0] == hashed_pw:
                messagebox.showinfo("Success", f"Welcome {username}!")
                self.username_entry.delete(0, tk.END)
                self.password_entry.delete(0, tk.END)
                self.controller.show_frame("LibraryFrame")
            else:
                messagebox.showerror("Error", "Invalid username or password.")
        except Exception as e:
            messagebox.showerror("Error", str(e))


class RegisterFrame(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller
        self.configure(bg="lightgray")

        tk.Label(self, text="Register", font=("Arial", 18, "bold"), bg="lightgray").pack(pady=20)

        tk.Label(self, text="Username:", bg="lightgray").pack()
        self.username_entry = tk.Entry(self)
        self.username_entry.pack()

        tk.Label(self, text="Password:", bg="lightgray").pack()
        self.password_entry = tk.Entry(self, show="*")
        self.password_entry.pack()

        tk.Button(self, text="Register", width=15, command=self.register_user).pack(pady=10)
        tk.Button(self, text="Back to Login", width=15, command=lambda: controller.show_frame("LoginFrame")).pack()

    def register_user(self):
        username = self.username_entry.get().strip()
        password = self.password_entry.get()
        if not username or not password:
            messagebox.showwarning("Input Error", "Please enter both username and password.")
            return

        hashed_pw = hash_password(password)

        try:
            db = connect_db()
            cursor = db.cursor()
            cursor.execute("INSERT INTO users (username, password) VALUES (%s, %s)", (username, hashed_pw))
            db.commit()
            db.close()
            messagebox.showinfo("Success", "Registration successful! Please login.")
            self.username_entry.delete(0, tk.END)
            self.password_entry.delete(0, tk.END)
            self.controller.show_frame("LoginFrame")
        except mysql.connector.IntegrityError:
            messagebox.showerror("Error", "Username already exists.")
        except Exception as e:
            messagebox.showerror("Error", str(e))


class LibraryFrame(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller
        self.configure(bg="lightblue")

        tk.Label(self, text="Library Management", font=("Arial", 18, "bold"), bg="lightblue").pack(pady=20)

        tk.Button(self, text="Add Book", width=25, command=self.add_book).pack(pady=5)
        tk.Button(self, text="Display All Books", width=25, command=self.display_books).pack(pady=5)
        tk.Button(self, text="Borrow Book", width=25, command=self.borrow_book).pack(pady=5)
        tk.Button(self, text="Return Book", width=25, command=self.return_book).pack(pady=5)
        tk.Button(self, text="Logout", width=25, command=lambda: controller.show_frame("LoginFrame")).pack(pady=20)

    def add_book(self):
        book_id = tk.simpledialog.askstring("Add Book", "Enter Book ID:")
        title = tk.simpledialog.askstring("Add Book", "Enter Title:")
        author = tk.simpledialog.askstring("Add Book", "Enter Author:")

        if not book_id or not title or not author:
            messagebox.showwarning("Input Error", "All fields are required.")
            return

        try:
            db = connect_db()
            cursor = db.cursor()
            cursor.execute("INSERT INTO books (book_id, title, author) VALUES (%s, %s, %s)",
                           (book_id, title, author))
            db.commit()
            db.close()
            messagebox.showinfo("Success", "Book added successfully!")
        except mysql.connector.IntegrityError:
            messagebox.showerror("Error", "Book ID already exists.")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def display_books(self):
        try:
            db = connect_db()
            cursor = db.cursor()
            cursor.execute("SELECT book_id, title, author, available FROM books")
            rows = cursor.fetchall()
            db.close()

            if rows:
                book_list = "\n".join([f"ID: {r[0]}, Title: {r[1]}, Author: {r[2]}, Available: {r[3]}" for r in rows])
            else:
                book_list = "No books found."

            messagebox.showinfo("All Books", book_list)
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def borrow_book(self):
        book_id = tk.simpledialog.askstring("Borrow Book", "Enter Book ID to borrow:")
        if not book_id:
            return
        try:
            db = connect_db()
            cursor = db.cursor()
            cursor.execute("SELECT available FROM books WHERE book_id = %s", (book_id,))
            result = cursor.fetchone()
            if result:
                if result[0] == 'Yes':
                    cursor.execute("UPDATE books SET available = 'No' WHERE book_id = %s", (book_id,))
                    db.commit()
                    messagebox.showinfo("Success", "Book borrowed successfully!")
                else:
                    messagebox.showwarning("Unavailable", "Book is already borrowed.")
            else:
                messagebox.showerror("Not Found", "Book ID not found.")
            db.close()
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def return_book(self):
        book_id = tk.simpledialog.askstring("Return Book", "Enter Book ID to return:")
        if not book_id:
            return
        try:
            db = connect_db()
            cursor = db.cursor()
            cursor.execute("SELECT available FROM books WHERE book_id = %s", (book_id,))
            result = cursor.fetchone()
            if result:
                if result[0] == 'No':
                    cursor.execute("UPDATE books SET available = 'Yes' WHERE book_id = %s", (book_id,))
                    db.commit()
                    messagebox.showinfo("Success", "Book returned successfully!")
                else:
                    messagebox.showinfo("Info", "Book was not borrowed.")
            else:
                messagebox.showerror("Not Found", "Book ID not found.")
            db.close()
        except Exception as e:
            messagebox.showerror("Error", str(e))


if __name__ == "__main__":
    app = LibraryApp()
    app.mainloop()
