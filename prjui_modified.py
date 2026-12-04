"""
Tkinter UI and MariaDB price management.
The database schema is created by this module if the database already exists.
Set DB_CONFIG through environment variables for real deployments.
"""
import os
import tkinter as tk
from tkinter import ttk, messagebox
from decimal import Decimal, InvalidOperation

DB_CONFIG = {
    "host": os.getenv("VEG_DB_HOST", "localhost"),
    "user": os.getenv("VEG_DB_USER", "veg_user"),
    "password": os.getenv("VEG_DB_PASSWORD", ""),
    "database": os.getenv("VEG_DB_NAME", "vegetable_billing"),
}

def connect_db():
    try:
        import mariadb
    except ImportError as exc:
        raise RuntimeError("Install the MariaDB Python connector: pip install mariadb") from exc
    return mariadb.connect(**DB_CONFIG)

def initialize_schema():
    """Create price and sales tables. Database itself must already exist."""
    conn = connect_db()
    try:
        cur = conn.cursor()
        cur.execute("""
            CREATE TABLE IF NOT EXISTS VegetableRate (
                VegetableID INT AUTO_INCREMENT PRIMARY KEY,
                VegetableName VARCHAR(100) NOT NULL,
                Rate DECIMAL(10,2) NOT NULL,
                Manager VARCHAR(100) NOT NULL DEFAULT 'admin',
                InDT TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
                INDEX idx_veg_time (VegetableName, InDT)
            )
        """)
        cur.execute("""
            CREATE TABLE IF NOT EXISTS Sales (
                SaleID BIGINT AUTO_INCREMENT PRIMARY KEY,
                CreatedAt TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
                TotalAmount DECIMAL(10,2) NOT NULL,
                Status VARCHAR(20) NOT NULL DEFAULT 'COMPLETED'
            )
        """)
        cur.execute("""
            CREATE TABLE IF NOT EXISTS SaleItems (
                SaleItemID BIGINT AUTO_INCREMENT PRIMARY KEY,
                SaleID BIGINT NOT NULL,
                VegetableName VARCHAR(100) NOT NULL,
                WeightKg DECIMAL(10,3) NOT NULL,
                RatePerKg DECIMAL(10,2) NOT NULL,
                Amount DECIMAL(10,2) NOT NULL,
                CONSTRAINT fk_sale_items_sale FOREIGN KEY (SaleID)
                    REFERENCES Sales(SaleID)
            )
        """)
        conn.commit()
    finally:
        conn.close()

def get_latest_rate(name):
    conn = connect_db()
    try:
        cur = conn.cursor()
        cur.execute(
            "SELECT Rate FROM VegetableRate WHERE VegetableName=? ORDER BY InDT DESC, VegetableID DESC LIMIT 1",
            (name,)
        )
        row = cur.fetchone()
        return Decimal(str(row[0])) if row else None
    finally:
        conn.close()

def save_rate(name, rate, manager="admin"):
    rate = Decimal(str(rate))
    if rate <= 0:
        raise ValueError("Rate must be greater than zero")
    conn = connect_db()
    try:
        cur = conn.cursor()
        cur.execute(
            "INSERT INTO VegetableRate (VegetableName, Rate, Manager) VALUES (?, ?, ?)",
            (name.strip(), rate, manager)
        )
        conn.commit()
    finally:
        conn.close()

def save_sale(items):
    """
    Persist one invoice and its items in one transaction.
    items: list of dicts {name, weight_kg, rate, amount}.
    Returns the new SaleID.
    """
    if not items:
        raise ValueError("Cannot save an empty sale")
    total = sum((Decimal(str(i["amount"])) for i in items), Decimal("0.00"))
    conn = connect_db()
    try:
        cur = conn.cursor()
        cur.execute("INSERT INTO Sales (TotalAmount) VALUES (?)", (total,))
        sale_id = cur.lastrowid
        for item in items:
            cur.execute(
                """INSERT INTO SaleItems
                   (SaleID, VegetableName, WeightKg, RatePerKg, Amount)
                   VALUES (?, ?, ?, ?, ?)""",
                (sale_id, item["name"], item["weight_kg"], item["rate"], item["amount"])
            )
        conn.commit()
        return sale_id
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()

class BillingUI:
    def __init__(self, root, on_scan, on_finish):
        self.root = root
        self.on_scan = on_scan
        self.on_finish = on_finish
        self.root.title("AI Vegetable Billing System")
        self.root.geometry("780x520")
        self.items = []

        heading = ttk.Label(root, text="AI & ML Vegetable Billing System",
                            font=("Arial", 18, "bold"))
        heading.pack(pady=12)

        self.status = tk.StringVar(value="Ready. Press Scan Vegetable to begin.")
        ttk.Label(root, textvariable=self.status).pack(pady=5)

        columns = ("name", "weight", "rate", "amount")
        self.tree = ttk.Treeview(root, columns=columns, show="headings", height=14)
        for col, title, width in [
            ("name", "Vegetable", 220), ("weight", "Weight (kg)", 140),
            ("rate", "Rate (₹/kg)", 140), ("amount", "Amount (₹)", 140)
        ]:
            self.tree.heading(col, text=title)
            self.tree.column(col, width=width, anchor="center")
        self.tree.pack(fill="both", expand=True, padx=12, pady=8)

        self.total_var = tk.StringVar(value="Total: ₹0.00")
        ttk.Label(root, textvariable=self.total_var,
                  font=("Arial", 14, "bold")).pack(pady=5)

        buttons = ttk.Frame(root)
        buttons.pack(pady=10)
        ttk.Button(buttons, text="Scan Vegetable",
                   command=self.scan_clicked).grid(row=0, column=0, padx=6)
        ttk.Button(buttons, text="Finish & Save Bill",
                   command=self.finish_clicked).grid(row=0, column=1, padx=6)
        ttk.Button(buttons, text="Clear Display",
                   command=self.clear).grid(row=0, column=2, padx=6)
        ttk.Button(buttons, text="Admin: Update Price",
                   command=self.admin_dialog).grid(row=0, column=3, padx=6)

    def scan_clicked(self):
        self.status.set("Scanning... Follow camera instructions.")
        self.root.update_idletasks()
        try:
            item = self.on_scan()
            if item:
                self.items.append(item)
                self.tree.insert("", "end", values=(
                    item["name"], f'{item["weight_kg"]:.3f}',
                    f'{item["rate"]:.2f}', f'{item["amount"]:.2f}'
                ))
                total = sum(Decimal(str(i["amount"])) for i in self.items)
                self.total_var.set(f"Total: ₹{total:.2f}")
                self.status.set(f'Added {item["name"]}.')
            else:
                self.status.set("Scan cancelled or no valid detection.")
        except Exception as exc:
            self.status.set("Operation failed.")
            messagebox.showerror("Scan error", str(exc))

    def finish_clicked(self):
        if not self.items:
            messagebox.showwarning("Empty bill", "Scan at least one vegetable first.")
            return
        try:
            sale_id, bill_text = self.on_finish(self.items)
            messagebox.showinfo("Invoice saved", f"Invoice #{sale_id}\n\n{bill_text}")
            self.items.clear()
            for row in self.tree.get_children():
                self.tree.delete(row)
            self.total_var.set("Total: ₹0.00")
            self.status.set(f"Invoice #{sale_id} saved successfully.")
        except Exception as exc:
            messagebox.showerror("Billing error", str(exc))

    def clear(self):
        self.items.clear()
        for row in self.tree.get_children():
            self.tree.delete(row)
        self.total_var.set("Total: ₹0.00")
        self.status.set("Current display cleared. No invoice was saved.")

    def admin_dialog(self):
        win = tk.Toplevel(self.root)
        win.title("Update Vegetable Price")
        win.geometry("360x220")
        ttk.Label(win, text="Vegetable name").pack(pady=(12, 2))
        name_entry = ttk.Entry(win, width=32)
        name_entry.pack()
        ttk.Label(win, text="Rate per kg (₹)").pack(pady=(10, 2))
        rate_entry = ttk.Entry(win, width=32)
        rate_entry.pack()

        def save():
            try:
                name = name_entry.get().strip()
                rate = Decimal(rate_entry.get().strip())
                if not name:
                    raise ValueError("Enter a vegetable name")
                save_rate(name, rate)
                messagebox.showinfo("Saved", f"New rate saved for {name}.", parent=win)
                win.destroy()
            except (ValueError, InvalidOperation, Exception) as exc:
                messagebox.showerror("Could not save rate", str(exc), parent=win)

        ttk.Button(win, text="Save New Rate", command=save).pack(pady=14)

def launch_ui(on_scan, on_finish):
    root = tk.Tk()
    BillingUI(root, on_scan, on_finish)
    root.mainloop()
