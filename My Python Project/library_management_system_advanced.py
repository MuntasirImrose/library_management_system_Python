# ==============================
# library_management_system_advanced.py
# ==============================

import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
from database.db_sqlite import DB_PATH, create_database

# -------------------- Library App --------------------
class LibraryApp:
    def __init__(self, root):
        self.root = root
        self.root.title("📚 Library Management System")
        self.root.geometry("950x650")

        # Connect to SQLite
        self.conn = sqlite3.connect(DB_PATH)
        self.cur = self.conn.cursor()

        # Title Label
        title_label = tk.Label(
            self.root,
            text="Library Management System",
            font=("Arial", 22, "bold"),
            bg="#0078D7",
            fg="white",
            pady=10
        )
        title_label.pack(fill="x")

        # Entry Frame
        self.entry_frame = tk.LabelFrame(self.root, text="Book Details", font=("Arial", 12, "bold"), padx=20, pady=10)
        self.entry_frame.pack(fill="x", padx=20, pady=15)

        # Input fields
        tk.Label(self.entry_frame, text="Title:", font=("Arial", 11)).grid(row=0, column=0, padx=10, pady=8)
        self.title_entry = tk.Entry(self.entry_frame, width=25)
        self.title_entry.grid(row=0, column=1, padx=10)

        tk.Label(self.entry_frame, text="Author:", font=("Arial", 11)).grid(row=0, column=2, padx=10, pady=8)
        self.author_entry = tk.Entry(self.entry_frame, width=25)
        self.author_entry.grid(row=0, column=3, padx=10)

        tk.Label(self.entry_frame, text="Genre:", font=("Arial", 11)).grid(row=1, column=0, padx=10, pady=8)
        self.genre_entry = tk.Entry(self.entry_frame, width=25)
        self.genre_entry.grid(row=1, column=1, padx=10)

        tk.Label(self.entry_frame, text="Year:", font=("Arial", 11)).grid(row=1, column=2, padx=10, pady=8)
        self.year_entry = tk.Entry(self.entry_frame, width=25)
        self.year_entry.grid(row=1, column=3, padx=10)

        # Buttons Frame
        btn_frame = tk.Frame(self.root)
        btn_frame.pack(pady=10)

        tk.Button(btn_frame, text="Add Book", command=self.add_book, width=15, bg="#28A745", fg="white", font=("Arial", 10, "bold")).grid(row=0, column=0, padx=10)
        tk.Button(btn_frame, text="View Books", command=self.view_books, width=15, bg="#007BFF", fg="white", font=("Arial", 10, "bold")).grid(row=0, column=1, padx=10)
        tk.Button(btn_frame, text="Visualize Genres", command=self.plot_genre_distribution, width=15, bg="#17A2B8", fg="white", font=("Arial", 10, "bold")).grid(row=0, column=2, padx=10)
        tk.Button(btn_frame, text="Exit", command=self.root.quit, width=15, bg="#DC3545", fg="white", font=("Arial", 10, "bold")).grid(row=0, column=3, padx=10)

        # Table Frame
        table_frame = tk.Frame(self.root)
        table_frame.pack(fill="both", expand=True, padx=20, pady=15)

        self.tree = ttk.Treeview(table_frame, columns=("ID", "Title", "Author", "Genre", "Year"), show="headings")
        for col in self.tree["columns"]:
            self.tree.heading(col, text=col)
            self.tree.column(col, anchor="center")
        self.tree.pack(fill="both", expand=True)

    # -------------------- Database Functions --------------------

    def add_book(self):
        title = self.title_entry.get()
        author = self.author_entry.get()
        genre = self.genre_entry.get()
        year = self.year_entry.get()

        if not title or not author:
            messagebox.showerror("Error", "Title and Author are required.")
            return

        try:
            self.cur.execute("INSERT INTO books (title, author, genre, year) VALUES (?, ?, ?, ?)", 
                             (title, author, genre, year))
            self.conn.commit()
            messagebox.showinfo("Success", "Book added successfully!")
            self.clear_entries()
            self.view_books()
        except Exception as e:
            messagebox.showerror("Database Error", str(e))

    def view_books(self):
        for item in self.tree.get_children():
            self.tree.delete(item)
        df = pd.read_sql_query("SELECT * FROM books", self.conn)
        for _, row in df.iterrows():
            self.tree.insert("", "end", values=tuple(row))

    def plot_genre_distribution(self):
        try:
            df = pd.read_sql_query("SELECT * FROM books", self.conn)
            if "genre" not in df.columns or df["genre"].dropna().empty:
                messagebox.showerror("Error", "No genre data available for visualization.")
                return

            df["genre"].value_counts().plot(kind="bar", color="teal", edgecolor="black")
            plt.title("Book Genre Distribution")
            plt.xlabel("Genre")
            plt.ylabel("Count")
            plt.tight_layout()
            plt.show()
        except Exception as e:
            messagebox.showerror("Error", f"Visualization failed: {e}")

    def clear_entries(self):
        self.title_entry.delete(0, tk.END)
        self.author_entry.delete(0, tk.END)
        self.genre_entry.delete(0, tk.END)
        self.year_entry.delete(0, tk.END)


# -------------------- Main Program --------------------
if __name__ == "__main__":
    create_database()
    root = tk.Tk()
    app = LibraryApp(root)
    root.mainloop()
