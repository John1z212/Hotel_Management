from datetime import datetime
from models.hotel import Hotel
from models.room import Room
from models.booking import Booking
from utils.data_handler import DataHandler

class HotelManager:
    def __init__(self):
        self.hotels = []
        self.rooms = []
        self.bookings = []
        DataHandler.load_data(self)

    def save(self):
        DataHandler.save_data(self)

    # ================= 1. HOTEL MANAGEMENT =================
    def add_hotel(self):
        valid_id = False
        while not valid_id:
            h_id = input("Enter new Hotel ID (or '0' to cancel): ")
            if h_id == '0': return print("Operation cancelled.")
            
            if not h_id:
                print("Error: Hotel ID cannot be empty.")
            elif any(h.hotel_id == h_id for h in self.hotels):
                print("Error: ID already exists! Please enter a unique ID.")
            else:
                valid_id = True
                
        name = ""
        while not name:
            name = input("Enter name (or '0' to cancel): ")
            if name == '0': return print("Operation cancelled.")
            if not name: print("Error: Name cannot be empty.")
                
        loc = ""
        while not loc:
            loc = input("Enter location (or '0' to cancel): ")
            if loc == '0': return print("Operation cancelled.")
            if not loc: print("Error: Location cannot be empty.")
        
        valid_rating = False
        while not valid_rating:
            try:
                rating_str = input("Enter rating 0-5 (or 'c' to cancel): ")
                if rating_str.lower() == 'c': return print("Operation cancelled.")
                
                rating = float(rating_str)
                new_hotel = Hotel(h_id, name, loc, rating)
                self.hotels.append(new_hotel)
                self.save()
                print("Success: Hotel added!")
                valid_rating = True
            except ValueError as e:
                print(f"Error: {e} or Invalid number format.")

    def update_hotel(self):
        search_id = input("Enter Hotel ID to update (or '0' to cancel): ")
        if search_id == '0': return print("Operation cancelled.")
        
        hotel = next((h for h in self.hotels if h.hotel_id == search_id), None)
        if not hotel:
            return print("Error: Hotel ID does not exist in the system.")
            
        updating = True
        while updating:
            choice = input("Update (1) Name, (2) Location, (3) Rating, (4) Exit: ")
            if choice == "1":
                new_name = ""
                while not new_name:
                    new_name = input("Enter new name (or '0' to cancel): ")
                    if new_name == '0': break
                    if not new_name: print("Error: Cannot be empty.")
                    else: hotel.name = new_name
            elif choice == "2":
                new_loc = ""
                while not new_loc:
                    new_loc = input("Enter new location (or '0' to cancel): ")
                    if new_loc == '0': break
                    if not new_loc: print("Error: Cannot be empty.")
                    else: hotel.location = new_loc
            elif choice == "3":
                valid_rating = False
                while not valid_rating:
                    try:
                        rating_str = input("Enter new rating 0-5 (or 'c' to cancel): ")
                        if rating_str.lower() == 'c': break
                        new_rating = float(rating_str)
                        hotel.rating = new_rating
                        valid_rating = True
                    except ValueError as e:
                        print(f"Error: {e}")
            elif choice == "4":
                updating = False
            else:
                print("Invalid choice.")
        self.save()
        print("Success: Hotel information updated!")

    def delete_hotel(self):
        search_id = input("Enter Hotel ID to delete (or '0' to cancel): ")
        if search_id == '0': return print("Operation cancelled.")
        
        hotel = next((h for h in self.hotels if h.hotel_id == search_id), None)
        if not hotel:
            return print("Error: Hotel ID not found.")
            
        has_linked_rooms = any(r.hotel_id == search_id for r in self.rooms)
        if has_linked_rooms:
            print("CRITICAL ERROR: Cannot delete this hotel. Rooms are still linked to it.")
        else:
            self.hotels.remove(hotel)
            self.save()
            print("Success: Hotel deleted permanently.")

    def display_hotels(self):
        if not self.hotels:
            print("Notice: No hotels exist.")
        else:
            for h in self.hotels:
                print(h)

    # ================= 2. ROOM MANAGEMENT =================
    def add_room(self):
        hotel_found = False
        while not hotel_found:
            h_id = input("Enter Hotel ID to add room to (or '0' to cancel): ")
            if h_id == '0': return print("Operation cancelled.")
            if any(h.hotel_id == h_id for h in self.hotels):
                hotel_found = True
            else:
                print("Error: Hotel ID does not exist.")
                
        valid_room = False
        while not valid_room:
            r_id = input("Enter new Room ID (or '0' to cancel): ")
            if r_id == '0': return print("Operation cancelled.")
            if not r_id: 
                print("Error: Room ID cannot be empty.")
            elif any(r.room_id == r_id for r in self.rooms):
                print("Error: Room ID exists.")
            else:
                valid_room = True

        valid_type = False
        while not valid_type:
            r_type = input("Enter Room Type - Single/Double/Suite (or '0' to cancel): ")
            if r_type == '0': return print("Operation cancelled.")
            if r_type in ["Single", "Double", "Suite"]: 
                valid_type = True
            else:
                print("Error: Invalid type.")

        price = -1
        while price <= 0:
            try:
                price_str = input("Enter Price (or '0' to cancel): ")
                if price_str == '0': return print("Operation cancelled.")
                price = float(price_str)
                if price <= 0: print("Error: Must be positive.")
            except ValueError:
                print("Error: Invalid number.")

        total_rooms = -1
        while total_rooms <= 0:
            try:
                rooms_str = input("Enter Total Rooms (or '0' to cancel): ")
                if rooms_str == '0': return print("Operation cancelled.")
                total_rooms = int(rooms_str)
                if total_rooms <= 0: print("Error: Must be positive.")
            except ValueError:
                print("Error: Invalid number.")
                
        new_room = Room(r_id, h_id, r_type, price, total_rooms)
        self.rooms.append(new_room)
        self.save()
        print("Success: Room added.")

    def update_room_capacity(self):
        search_id = input("Enter Room ID to update (or '0' to cancel): ")
        if search_id == '0': return print("Operation cancelled.")
        
        room = next((r for r in self.rooms if r.room_id == search_id), None)
        if not room: return print("Error: Room not found.")
        
        updating = True
        while updating:
            choice = input("Update (1) Price, (2) Total capacity, (3) Save & Exit: ")
            if choice == "1":
                valid_price = False
                while not valid_price:
                    try:
                        p_str = input("Enter new price (or '0' to cancel): ")
                        if p_str == '0': break
                        new_price = float(p_str)
                        if new_price > 0: 
                            room.price_per_night = new_price
                            valid_price = True
                        else:
                            print("Error: Price must be positive.")
                    except ValueError:
                        print("Error: Invalid input.")
            elif choice == "2":
                valid_cap = False
                while not valid_cap:
                    try:
                        c_str = input("Enter new total rooms (or '0' to cancel): ")
                        if c_str == '0': break
                        new_total = int(c_str)
                        booked_rooms = room.total_rooms - room.available_rooms
                        if new_total < booked_rooms:
                            print(f"CRITICAL ERROR: Cannot reduce total below currently booked rooms ({booked_rooms}).")
                        else:
                            room.total_rooms = new_total
                            room.available_rooms = new_total - booked_rooms
                            valid_cap = True
                    except ValueError:
                        print("Error: Invalid input.")
            elif choice == "3":
                updating = False
            else:
                print("Invalid choice.")
        self.save()
        print("Update successful.")

    def delete_room(self):
        search_id = input("Enter Room ID to delete (or '0' to cancel): ")
        if search_id == '0': return print("Operation cancelled.")
        
        room = next((r for r in self.rooms if r.room_id == search_id), None)
        if not room: return print("Error: Not found.")
            
        has_history = any(b.room_id == search_id for b in self.bookings)
        if has_history:
            print("CRITICAL ERROR: Cannot delete room. It exists in booking history.")
        else:
            self.rooms.remove(room)
            self.save()
            print("Success: Room deleted permanently.")

    def display_rooms(self):
        if not self.rooms:
            print("Notice: No rooms found.")
        else:
            for r in self.rooms: print(r)

    # ================= 3. BOOKING MANAGEMENT =================
    def create_booking(self):
        today_str = datetime.now().strftime("%Y-%m-%d")
        room_found = False
        while not room_found:
            room_id = input("Enter Room ID to book (or '0' to cancel): ")
            if room_id == '0': return print("Operation cancelled.")
            
            room = next((r for r in self.rooms if r.room_id == room_id), None)
            if not room:
                print("Error: Room ID does not exist.")
            elif room.available_rooms <= 0:
                print("Error: Room is fully booked. Please choose another room.")
            else:
                room_found = True
                
        customer = ""
        while not customer:
            customer = input("Enter Customer Name (or '0' to cancel): ")
            if customer == '0': return print("Operation cancelled.")
            if not customer: print("Error: Name cannot be empty.")

        dates_valid = False
        while not dates_valid:
            try:
                in_str = input("Enter Check-in Date YYYY-MM-DD (or '0' to cancel): ")
                if in_str == '0': return print("Operation cancelled.")
                
                out_str = input("Enter Check-out Date YYYY-MM-DD (or '0' to cancel): ")
                if out_str == '0': return print("Operation cancelled.")
                
                check_in = datetime.strptime(in_str, "%Y-%m-%d")
                check_out = datetime.strptime(out_str, "%Y-%m-%d")
                
                if check_out < check_in:
                    print("Logic Error: Check-out date cannot be before Check-in date.")
                else:
                    dates_valid = True
            except ValueError:
                print("Error: Invalid date format or non-existent date.")
                
        room.available_rooms -= 1
        b_id = f"B{len(self.bookings) + 1}"
        
        new_booking = Booking(b_id, room_id, customer, in_str, out_str, today_str, room.price_per_night)
        self.bookings.append(new_booking)
        self.save()
        print(f"Success! Booking created. Total bill: ${new_booking.calculate_total()}")

    def cancel_booking(self):
        b_id = input("Enter Booking ID to cancel (or '0' to go back): ")
        if b_id == '0': return print("Operation cancelled.")
        
        booking = next((b for b in self.bookings if b.booking_id == b_id), None)
        if not booking: return print("Error: Not found.")
        
        linked_room = next((r for r in self.rooms if r.room_id == booking.room_id), None)
        if linked_room: linked_room.available_rooms += 1
            
        self.bookings.remove(booking)
        self.save()
        print("Success: Booking cancelled and inventory restored.")

    def view_bookings(self):
        if not self.bookings:
            print("Notice: No bookings exist.")
        else:
            for b in self.bookings: print(b)

    def modify_booking(self):
        b_id = input("Enter Booking ID to modify (or '0' to cancel): ")
        if b_id == '0': return print("Operation cancelled.")
        
        b = next((booking for booking in self.bookings if booking.booking_id == b_id), None)
        if not b: return print("Error: Booking ID does not exist.")
        
        print(f"Modifying Booking for: {b.customer_name}")
        
        dates_valid = False
        while not dates_valid:
            try:
                in_str = input("Enter NEW Check-in Date YYYY-MM-DD (or '0' to cancel): ")
                if in_str == '0': return print("Operation cancelled.")
                
                out_str = input("Enter NEW Check-out Date YYYY-MM-DD (or '0' to cancel): ")
                if out_str == '0': return print("Operation cancelled.")
                
                new_in = datetime.strptime(in_str, "%Y-%m-%d")
                new_out = datetime.strptime(out_str, "%Y-%m-%d")
                
                if new_out < new_in: 
                    print("Logic Error: Check-out date cannot be before Check-in date.")
                else:
                    dates_valid = True
            except ValueError:
                print("Error: Invalid date format or non-existent date.")
                
        b.check_in_date = in_str
        b.check_out_date = out_str
        self.save()
        print(f"Success: Booking updated. New Total Bill is: ${b.calculate_total()}")

    # ================= 4. SEARCH & SORT =================
    def search_available_rooms(self):
        valid_choice = False
        while not valid_choice:
            choice = input("Search by: (1) Hotel Name, (2) Location, (3) Room Type, (4) Date, (0) Cancel: ")
            if choice == '0': return print("Operation cancelled.")
            if choice in ["1", "2", "3", "4"]: valid_choice = True
            else: print("Error: Invalid choice.")

        keyword = ""
        if choice != "4":
            while not keyword:
                keyword = input("Enter search keyword (or '0' to cancel): ").lower()
                if keyword == '0': return print("Operation cancelled.")
                if not keyword: print("Error: Keyword cannot be empty.")
        else:
            valid_date = False
            while not valid_date:
                try:
                    date_str = input("Enter Check-in Date YYYY-MM-DD (or '0' to cancel): ")
                    if date_str == '0': return print("Operation cancelled.")
                    datetime.strptime(date_str, "%Y-%m-%d")
                    valid_date = True
                except ValueError:
                    print("Error: Invalid date format.")

        print("--- Search Results ---")
        found = 0
        for room in self.rooms:
            if room.available_rooms > 0:
                hotel = next((h for h in self.hotels if h.hotel_id == room.hotel_id), None)
                is_match = False
                
                if choice == "1" and hotel and keyword in hotel.name.lower(): is_match = True
                elif choice == "2" and hotel and keyword in hotel.location.lower(): is_match = True
                elif choice == "3" and keyword in room.room_type.lower(): is_match = True
                elif choice == "4": is_match = True 
                
                if is_match and hotel:
                    print(f"Room ID: {room.room_id} | Hotel: {hotel.name} | Type: {room.room_type} | Price: ${room.price_per_night} | Available: {room.available_rooms}")
                    found += 1
                    
        if found == 0: print("Notice: No available rooms found matching your criteria.")

    def search_booking_history(self):
        name = ""
        while not name:
            name = input("Enter Customer Name to search (or '0' to cancel): ").lower()
            if name == '0': return print("Operation cancelled.")
            if not name: print("Error: Cannot be empty.")
            
        print(f"--- Booking History for: {name} ---")
        found = 0
        for b in self.bookings:
            if name in b.customer_name.lower():
                print(b)
                found += 1
        if found == 0: print("Notice: No bookings found.")

    def sort_rooms(self):
        valid_criteria = False
        while not valid_criteria:
            criteria = input("Sort by: (1) Price, (2) Rating, (3) Available Rooms, (0) Cancel: ")
            if criteria == '0': return print("Operation cancelled.")
            if criteria in ["1", "2", "3"]: valid_criteria = True
            
        valid_order = False
        while not valid_order:
            order = input("Order: (1) Ascending (Low to High), (2) Descending (High to Low): ")
            if order in ["1", "2"]: valid_order = True

        n = len(self.rooms)
        for i in range(n - 1):
            for j in range(n - i - 1):
                should_swap = False
                val1, val2 = 0, 0
                
                if criteria == "1":
                    val1 = self.rooms[j].price_per_night
                    val2 = self.rooms[j+1].price_per_night
                elif criteria == "2":
                    h1 = next((h for h in self.hotels if h.hotel_id == self.rooms[j].hotel_id), None)
                    h2 = next((h for h in self.hotels if h.hotel_id == self.rooms[j+1].hotel_id), None)
                    val1 = h1.rating if h1 else 0
                    val2 = h2.rating if h2 else 0
                elif criteria == "3":
                    val1 = self.rooms[j].available_rooms
                    val2 = self.rooms[j+1].available_rooms

                if order == "1" and val1 > val2: should_swap = True
                elif order == "2" and val1 < val2: should_swap = True

                if should_swap:
                    self.rooms[j], self.rooms[j+1] = self.rooms[j+1], self.rooms[j]
                    
        print("Sorting Complete! Run 'Display Rooms' to see the sorted list.")

    def sort_bookings_by_nights(self):
        if len(self.bookings) < 2:
            return print("Notice: Not enough bookings to sort.")
            
        n = len(self.bookings)
        for i in range(n - 1):
            for j in range(n - i - 1):
                if self.bookings[j].calculate_nights() < self.bookings[j+1].calculate_nights():
                    self.bookings[j], self.bookings[j+1] = self.bookings[j+1], self.bookings[j]
                    
        print("Bookings Sorted by Number of Nights (Descending)!")
        self.view_bookings()