
import tkinter as tk
from tkinter import messagebox
from tkinter import ttk
import database
from home import HomeFrame
from booking import BookingFrame
from reservations import ReservationsFrame
from edit_reservation import EditReservationFrame

class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Flight Reservation")
        self.geometry("800x520")
        self.resizable(False, False)

        # container for frames
        container = tk.Frame(self)
        container.pack(fill="both", expand=True)

        self.frames = {}
        for F in (HomeFrame, BookingFrame, ReservationsFrame, EditReservationFrame):
            frame = F(parent=container, controller=self)
            self.frames[F.__name__] = frame
            frame.grid(row=0, column=0, sticky="nsew")

        self.show_frame("HomeFrame")

    def show_frame(self, name, **kwargs):
        frame = self.frames.get(name)
        if not frame:
            return
        if hasattr(frame, "refresh"):
            frame.refresh(**kwargs)
        frame.tkraise()

if __name__ == "__main__":
    database.init_db()
    app = App()
    app.mainloop()
