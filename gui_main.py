import tkinter as tk
from tkinter import messagebox, simpledialog
from models import get_tables, get_menu_items, create_order, get_pending_orders, get_order_items, get_table_name, complete_order
from utils import format_bill
import threading
import gui_kitchen

class MainApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Restaurant POS System")

        # Tables and menu
        self.tables = get_tables()
        self.menu = get_menu_items()
        self.selected_table_id = None
        self.order_items = {}  # menu_item_id: qty

        # Build UI
        self.build_ui()

        # Start kitchen screen in separate thread
        self.kitchen_thread = threading.Thread(target=gui_kitchen.run_kitchen_screen, daemon=True)
        self.kitchen_thread.start()

    def build_ui(self):
        frame = tk.Frame(self.root)
        frame.pack(padx=10, pady=10)

        # Table selection
        lbl_table = tk.Label(frame, text="Select Table:")
        lbl_table.grid(row=0, column=0, sticky="w")
        self.combo_tables = tk.StringVar()
        self.table_menu = tk.OptionMenu(frame, self.combo_tables, *[t[1] for t in self.tables])
        self.table_menu.grid(row=0, column=1, sticky="w")

        # Menu items with quantity entry
        lbl_menu = tk.Label(frame, text="Menu Items:")
        lbl_menu.grid(row=1, column=0, sticky="w")

        self.menu_vars = {}
        self.qty_entries = {}

        menu_frame = tk.Frame(frame)
        menu_frame.grid(row=2, column=0, columnspan=2, sticky="w")

        for i, (item_id, name, price) in enumerate(self.menu):
            lbl = tk.Label(menu_frame, text=f"{name} ({price})")
            lbl.grid(row=i, column=0, sticky="w")
            var = tk.IntVar(value=0)
            self.menu_vars[item_id] = var
            qty = tk.Spinbox(menu_frame, from_=0, to=20, width=5, textvariable=var)
            qty.grid(row=i, column=1)
            self.qty_entries[item_id] = qty

        # Buttons
        btn_order = tk.Button(frame, text="Place Order", command=self.place_order)
        btn_order.grid(row=3, column=0, pady=10)

        btn_pending = tk.Button(frame, text="View Pending Orders", command=self.view_pending_orders)
        btn_pending.grid(row=3, column=1, pady=10)

    def place_order(self):
        table_name = self.combo_tables.get()
        if not table_name:
            messagebox.showerror("Error", "Please select a table")
            return
        
        table = next((t for t in self.tables if t[1] == table_name), None)
        if not table:
            messagebox.showerror("Error", "Selected table not found")
            return

        items_to_order = []
        for item_id, var in self.menu_vars.items():
            qty = var.get()
            if qty > 0:
                items_to_order.append((item_id, qty))

        if not items_to_order:
            messagebox.showerror("Error", "Please select at least one item")
            return

        order_id, total = create_order(table[0], items_to_order)
        items = get_order_items(order_id)
        bill_text = format_bill(order_id, table_name, items, total)

        messagebox.showinfo("Order Placed", f"Order successfully placed.\n\n{bill_text}")

        # Reset UI for next order
        self.reset_ui()

    def view_pending_orders(self):
        orders = get_pending_orders()
        if not orders:
            messagebox.showinfo("Pending Orders", "No pending orders.")
            return
        
        orders_str = "\n".join(
            f"Order ID: {o[0]}, Table: {get_table_name(o[1])}, Total: {o[2]:.2f}"
            for o in orders
        )
        messagebox.showinfo("Pending Orders", orders_str)

    def reset_ui(self):
        self.combo_tables.set('')
        for var in self.menu_vars.values():
            var.set(0)


def run_app():
    root = tk.Tk()
    app = MainApp(root)
    root.mainloop()


if __name__ == "__main__":
    run_app()
