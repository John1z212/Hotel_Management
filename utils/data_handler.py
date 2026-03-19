import os
from models.hotel import Hotel
from models.room import Room
from models.booking import Booking

class DataHandler:
    HOTEL_FILE = "data/hotels.txt"
    ROOM_FILE = "data/rooms.txt"
    BOOKING_FILE = "data/bookings.txt"

    @staticmethod
    def load_data(manager):
        try:
            with open(DataHandler.HOTEL_FILE, "r") as f:
                for line in f:
                    if line.strip():
                        h_id, name, loc, rating = line.strip().split("|")
                        manager.hotels.append(Hotel(h_id, name, loc, float(rating)))
        except FileNotFoundError:
            pass
            
        try:
            with open(DataHandler.ROOM_FILE, "r") as f:
                for line in f:
                    if line.strip():
                        r_id, h_id, r_type, price, total, avail = line.strip().split("|")
                        room = Room(r_id, h_id, r_type, float(price), int(total))
                        room.available_rooms = int(avail)
                        manager.rooms.append(room)
        except FileNotFoundError:
            pass

        try:
            with open(DataHandler.BOOKING_FILE, "r") as f:
                for line in f:
                    if line.strip():
                        parts = line.strip().split("|")
                        if len(parts) == 7:
                            b_id, r_id, cus, c_in, c_out, b_date, price = parts
                        else:
                            b_id, r_id, cus, c_in, c_out, price = parts
                            b_date = "2026-01-01" 
                            
                        manager.bookings.append(Booking(b_id, r_id, cus, c_in, c_out, b_date, float(price)))
        except FileNotFoundError:
            pass

    @staticmethod
    def save_data(manager):
        os.makedirs("data", exist_ok=True)
        try:
            with open(DataHandler.HOTEL_FILE, "w") as f:
                for h in manager.hotels:
                    f.write(f"{h.hotel_id}|{h.name}|{h.location}|{h.rating}\n")
                    
            with open(DataHandler.ROOM_FILE, "w") as f:
                for r in manager.rooms:
                    f.write(f"{r.room_id}|{r.hotel_id}|{r.room_type}|{r.price_per_night}|{r.total_rooms}|{r.available_rooms}\n")
                    
            with open(DataHandler.BOOKING_FILE, "w") as f:
                for b in manager.bookings:
                    f.write(f"{b.booking_id}|{b.room_id}|{b.customer_name}|{b.check_in_date}|{b.check_out_date}|{b.booking_date}|{b.price_per_night}\n")
        except IOError as e:
            print(f"CRITICAL ERROR: Failed to write data to disk. Details: {e}")