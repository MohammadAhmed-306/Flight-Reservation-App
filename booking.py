
import tkinter as tk
from tkinter import messagebox
import database

class BookingFrame(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller

        tk.Label(self, text="Book a Flight", font=("Segoe UI", 16)).pack(pady=10)

        form = tk.Frame(self)
        form.pack(pady=8)

        labels = ["Name", "Flight Number", "Departure", "Destination", "Date (YYYY-MM-DD)", "Seat Number"]
        self.entries = {}

        for i, lab in enumerate(labels):
            tk.Label(form, text=lab).grid(row=i, column=0, sticky="e", padx=6, pady=6)
            ent = tk.Entry(form, width=40)
            ent.grid(row=i, column=1, padx=6, pady=6)
            self.entries[lab] = ent

        btn_frame = tk.Frame(self)
        btn_frame.pack(pady=10)

        tk.Button(btn_frame, text="Submit", command=self.submit).grid(row=0, column=0, padx=6)
        tk.Button(btn_frame, text="Back", command=lambda: controller.show_frame("HomeFrame")).grid(row=0, column=1, padx=6)

    def submit(self):
        vals = [self.entries[k].get().strip() for k in self.entries]
        if any(v == "" for v in vals):
            messagebox.showwarning("Validation", "Please fill all fields.")
            return
        database.add_reservation(vals[0], vals[1], vals[2], vals[3], vals[4], vals[5])
        messagebox.showinfo("Success", "Reservation saved.")
        # clear entries
        for e in self.entries.values():
            e.delete(0, "end")
        self.controller.show_frame("ReservationsFrame")
