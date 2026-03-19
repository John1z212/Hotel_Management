from datetime import datetime

class Booking:
    def __init__(self, booking_id: str, room_id: str, customer_name: str, check_in: str, check_out: str, booking_date: str, price_per_night: float):
        self._booking_id = booking_id
        self.room_id = room_id
        self.customer_name = customer_name
        self.check_in_date = check_in
        self.check_out_date = check_out
        self.booking_date = booking_date
        self._price_per_night = float(price_per_night)

    @property
    def booking_id(self): 
        return self._booking_id
        
    @property
    def price_per_night(self): 
        return self._price_per_night

    def calculate_nights(self):
        d1 = datetime.strptime(self.check_in_date, "%Y-%m-%d")
        d2 = datetime.strptime(self.check_out_date, "%Y-%m-%d")
        nights = (d2 - d1).days
        return 1 if nights == 0 else nights

    def calculate_total(self):
        return self.calculate_nights() * self._price_per_night

    def __str__(self):
        return f"Booking {self._booking_id} | Cus: {self.customer_name} | Room: {self.room_id} | Booked on: {self.booking_date} | Stay: {self.check_in_date} to {self.check_out_date} | Total: ${self.calculate_total()}"