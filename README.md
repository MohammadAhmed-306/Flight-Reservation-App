#  Flight Reservation System (Tkinter + SQLite)

##  Overview
This project is a **simple desktop Flight Reservation System** built with **Python (Tkinter for GUI)** and **SQLite (for database)**.  
The application allows users to:
- Book new flight reservations  
- View all reservations  
- Update reservation details  
- Delete reservations  

It is designed with a **multi-page interface** for smooth navigation and supports **CRUD operations** with persistent storage.  

---

##  Features
- **Graphical User Interface (GUI)** using Tkinter  
- **SQLite database integration** with a `reservations` table  
- **CRUD functionality**: Create, Read, Update, Delete reservations  
- **Multi-page navigation**: Home, Booking, Reservations list, Edit reservation  
- **Executable packaging**: Ready to be exported as a `.exe` with PyInstaller  
- **Sample data** included in `flights.db`  

---

##  Project Structure
```
flight_reservation_app/
│── main.py               # Application entry point
│── database.py           # Database setup & CRUD functions
│── home.py               # Home Page UI
│── booking.py            # Flight Booking Page
│── reservations.py       # Reservations List Page
│── edit_reservation.py   # Edit/Delete Reservation Page
│── flights.db            # SQLite database file (with sample data)
│── requirements.txt      # Project dependencies
│── README.md             # Documentation
```

---

##  Database Schema
The SQLite database `flights.db` contains one table:  
**Table: reservations**
- `id` (INTEGER, Primary Key, Auto Increment)  
- `name` (TEXT)  
- `flight_number` (TEXT)  
- `departure` (TEXT)  
- `destination` (TEXT)  
- `date` (TEXT, YYYY-MM-DD format)  
- `seat_number` (TEXT)  

Sample records are included for demonstration.  

---

##  How to Run (Development Mode)
1. Ensure Python 3.8+ is installed.  
2. Clone or extract the project folder.  
3. (Optional) Create a virtual environment:  
   ```bash
   python -m venv venv
   source venv/bin/activate   # Windows: venv\Scripts\activate
   ```
4. Install dependencies:  
   ```bash
   pip install -r requirements.txt
   ```
5. Run the application:  
   ```bash
   python main.py
   ```

---

##  Build as Executable (.exe)
This app can be packaged into a Windows `.exe` using **PyInstaller**.

1. Install PyInstaller:
   ```bash
   pip install pyinstaller
   ```
2. Navigate to the project folder and run:
   ```bash
   pyinstaller --onefile --windowed --add-data "flights.db;." main.py
   ```
   - `--onefile` → generates a single executable  
   - `--windowed` → runs without a terminal window  
   - `--add-data "flights.db;."` → ensures the database is bundled alongside the exe  

3. The executable will be created in:
   ```
   dist/main.exe
   ```
4. Place `flights.db` in the same folder as `main.exe` to ensure persistence of reservations.  

---

##  Deliverables Checklist
-  Source code files (`.py`)  
-  SQLite database (`flights.db`)  
-  `requirements.txt`  
-  `README.md` (this document)  
-  Packaged `.exe` (via PyInstaller)  
-  Submission ZIP containing all deliverables  

---

##  Author
- **Mohammad Ahmed Ayman**  
- Python Programming Graduation Project — *SprintUP*  
