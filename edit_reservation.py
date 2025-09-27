
import tkinter as tk
from tkinter import messagebox
import database

class EditReservationFrame(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller
        tk.Label(self, text="Edit Reservation", font=("Segoe UI", 16)).pack(pady=8)

        form = tk.Frame(self)
        form.pack(pady=6)

        labels = ["Name", "Flight Number", "Departure", "Destination", "Date (YYYY-MM-DD)", "Seat Number"]
        self.entries = {}
        for i, lab in enumerate(labels):
            tk.Label(form, text=lab).grid(row=i, column=0, sticky="e", padx=6, pady=6)
            ent = tk.Entry(form, width=40)
            ent.grid(row=i, column=1, padx=6, pady=6)
            self.entries[lab] = ent

        btns = tk.Frame(self)
        btns.pack(pady=8)
        tk.Button(btns, text="Update", command=self.update).grid(row=0, column=0, padx=6)
        tk.Button(btns, text="Back", command=lambda: controller.show_frame("ReservationsFrame")).grid(row=0, column=1, padx=6)

        self.current_id = None

    def refresh(self, res_id=None):
        # called when frame is shown
        if res_id is None:
            return
        row = database.get_reservation(res_id)
        if not row:
            messagebox.showerror("Error", "Reservation not found.")
            self.controller.show_frame("ReservationsFrame")
            return
        self.current_id = res_id
        values = [row["name"], row["flight_number"], row["departure"], row["destination"], row["date"], row["seat_number"]]
        for k, v in zip(self.entries.keys(), values):
            ent = self.entries[k]
            ent.delete(0, "end")
            ent.insert(0, v)

    def update(self):
        if self.current_id is None:
            messagebox.showwarning("Error", "Nothing to update.")
            return
        vals = [self.entries[k].get().strip() for k in self.entries]
        if any(v == "" for v in vals):
            messagebox.showwarning("Validation", "Please fill all fields.")
            return
        database.update_reservation(self.current_id, vals[0], vals[1], vals[2], vals[3], vals[4], vals[5])
        messagebox.showinfo("Updated", "Reservation updated.")
        self.controller.show_frame("ReservationsFrame")
