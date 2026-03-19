from services.hotel_manager import HotelManager

def main():
    manager = HotelManager()
    while True:
        print("\n" + "="*45)
        print(" HOTEL ROOM BOOKING MANAGEMENT SYSTEM ")
        print("="*45)
        print("1. Manage Hotels")
        print("2. Manage Rooms")
        print("3. Booking Management")
        print("4. Search & Sort")
        print("0. Exit")
        
        choice = input("Select an option: ")
        
        if choice == "1":
            while True:
                print("\n--- Hotel Management ---")
                print("1. Add Hotel | 2. Update Hotel | 3. Delete Hotel | 4. Display All | 0. Back")
                sub = input("Select: ")
                if sub == "1": manager.add_hotel()
                elif sub == "2": manager.update_hotel()
                elif sub == "3": manager.delete_hotel()
                elif sub == "4": manager.display_hotels()
                elif sub == "0": break
                else: print("Invalid option. Please try again.")
                
        elif choice == "2":
            while True:
                print("\n--- Room Management ---")
                print("1. Add Room | 2. Update Capacity/Price | 3. Delete Room | 4. Display All | 0. Back")
                sub = input("Select: ")
                if sub == "1": manager.add_room()
                elif sub == "2": manager.update_room_capacity()
                elif sub == "3": manager.delete_room()
                elif sub == "4": manager.display_rooms()
                elif sub == "0": break
                else: print("Invalid option. Please try again.")
                
        elif choice == "3":
            while True:
                print("\n--- Booking Management ---")
                print("1. Create Booking | 2. Cancel Booking | 3. View All | 4. Modify Booking | 0. Back")
                sub = input("Select: ")
                if sub == "1": manager.create_booking()
                elif sub == "2": manager.cancel_booking()
                elif sub == "3": manager.view_bookings()
                elif sub == "4": manager.modify_booking()
                elif sub == "0": break
                else: print("Invalid option. Please try again.")
                
        elif choice == "4":
            while True:
                print("\n--- Search & Sort ---")
                print("1. Search Available Rooms | 2. Search Booking History")
                print("3. Sort Rooms             | 4. Sort Bookings by Nights | 0. Back")
                sub = input("Select: ")
                if sub == "1": manager.search_available_rooms()
                elif sub == "2": manager.search_booking_history()
                elif sub == "3": manager.sort_rooms()
                elif sub == "4": manager.sort_bookings_by_nights()
                elif sub == "0": break
                else: print("Invalid option. Please try again.")
                
        elif choice == "0":
            print("Exiting System. Goodbye!")
            break
        else:
            print("Invalid option. Please try again.")

if __name__ == "__main__":
    main()