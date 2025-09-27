
import tkinter as tk

class HomeFrame(tk.Frame):
    def __init__(self, parent, controller):
        super().__init__(parent)
        self.controller = controller

        title = tk.Label(self, text="Simple Flight Reservation", font=("Segoe UI", 18))
        title.pack(pady=16)

        desc = tk.Label(self, text="Choose an action:", font=("Segoe UI", 11))
        desc.pack(pady=8)

        btn_book = tk.Button(self, text="Book Flight", width=20, height=2,
                             command=lambda: controller.show_frame("BookingFrame"))
        btn_view = tk.Button(self, text="View Reservations", width=20, height=2,
                             command=lambda: controller.show_frame("ReservationsFrame"))

        btn_book.pack(pady=10)
        btn_view.pack(pady=10)
