class Room:
    def __init__(self, room_id: str, hotel_id: str, room_type: str, price_per_night: float, total_rooms: int):
        self._room_id = room_id
        self._hotel_id = hotel_id
        self.room_type = room_type
        self.price_per_night = float(price_per_night)
        self.total_rooms = int(total_rooms)
        self.available_rooms = int(total_rooms)

    @property
    def room_id(self): 
        return self._room_id
        
    @property
    def hotel_id(self): 
        return self._hotel_id

    def __str__(self):
        return f"Room {self._room_id} (Hotel {self._hotel_id}) | Type: {self.room_type} | Price: ${self.price_per_night} | Avail: {self.available_rooms}/{self.total_rooms}"