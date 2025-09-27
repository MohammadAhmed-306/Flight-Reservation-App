
import tkinter as tk
from tkinter import ttk, messagebox
import database

class ReservationsFrame(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller

        tk.Label(self, text="Reservations", font=("Segoe UI", 16)).pack(pady=8)

        toolbar = tk.Frame(self)
        toolbar.pack(fill="x", padx=10)
        tk.Button(toolbar, text="New Booking", command=lambda: controller.show_frame("BookingFrame")).pack(side="left")
        tk.Button(toolbar, text="Refresh", command=self.refresh).pack(side="left", padx=8)
        tk.Button(toolbar, text="Back Home", command=lambda: controller.show_frame("HomeFrame")).pack(side="right")

        columns = ("id","name","flight_number","departure","destination","date","seat_number")
        self.tree = ttk.Treeview(self, columns=columns, show="headings", height=15)
        for col in columns:
            self.tree.heading(col, text=col.title())
            self.tree.column(col, width=100, anchor="center")
        self.tree.column("name", width=160, anchor="w")
        self.tree.pack(padx=10, pady=8, expand=True, fill="both")

        btns = tk.Frame(self)
        btns.pack(pady=6)
        tk.Button(btns, text="Edit Selected", command=self.edit_selected).grid(row=0, column=0, padx=6)
        tk.Button(btns, text="Delete Selected", command=self.delete_selected).grid(row=0, column=1, padx=6)

        self.refresh()

    def refresh(self, **kwargs):
        for r in self.tree.get_children():
            self.tree.delete(r)
        rows = database.get_all_reservations()
        for row in rows:
            self.tree.insert("", "end", values=(row["id"], row["name"], row["flight_number"], row["departure"], row["destination"], row["date"], row["seat_number"]))

    def get_selected_id(self):
        sel = self.tree.selection()
        if not sel:
            messagebox.showwarning("Select", "Please select a reservation first.")
            return None
        item = self.tree.item(sel[0])
        return item["values"][0]

    def edit_selected(self):
        rid = self.get_selected_id()
        if rid:
            self.controller.show_frame("EditReservationFrame", res_id=rid)

    def delete_selected(self):
        rid = self.get_selected_id()
        if not rid:
            return
        if messagebox.askyesno("Confirm", "Delete selected reservation?"):
            database.delete_reservation(rid)
            messagebox.showinfo("Deleted", "Reservation deleted.")
            self.refresh()
