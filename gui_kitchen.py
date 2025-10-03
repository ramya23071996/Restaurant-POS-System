import tkinter as tk
from models import get_pending_orders, get_order_items, get_table_name, complete_order
from utils import format_bill

class KitchenScreen:
    def __init__(self, root):
        self.root = root
        self.root.title("Kitchen Screen")
        self.root.geometry("400x400")

        self.lbl_title = tk.Label(self.root, text="Pending Orders:")
        self.lbl_title.pack(pady=10)

        self.listbox = tk.Listbox(self.root)
        self.listbox.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        btn_complete = tk.Button(self.root, text="Mark as Completed", command=self.complete_selected)
        btn_complete.pack(pady=10)

        self.load_orders()

        # Refresh orders every 10 seconds
        self.root.after(10000, self.refresh)

    def load_orders(self):
        self.listbox.delete(0, tk.END)
        self.orders = get_pending_orders()
        for order in self.orders:
            order_id = order[0]
            table_name = get_table_name(order[1])
            total = order[2]
            items = get_order_items(order_id)
            formatted = format_bill(order_id, table_name, items, total)
            self.listbox.insert(tk.END, f"Order {order_id} - {table_name}")
            for line in formatted.split('\n')[2:]:
                self.listbox.insert(tk.END, f"    {line}")
            self.listbox.insert(tk.END, "")

    def refresh(self):
        self.load_orders()
        self.root.after(10000, self.refresh)

    def complete_selected(self):
        selection = self.listbox.curselection()
        if not selection:
            return
        # Find corresponding order by matching "Order {id}" string
        selected_line = self.listbox.get(selection[0])
        if not selected_line.startswith("Order"):
            return

        order_id = int(selected_line.split()[1])
        complete_order(order_id)
        self.load_orders()


def run_kitchen_screen():
    root = tk.Tk()
    kitchen = KitchenScreen(root)
    root.mainloop()
