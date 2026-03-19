class Hotel:
    def __init__(self, hotel_id: str, name: str, location: str, rating: float):
        self._hotel_id = hotel_id
        self.name = name
        self.location = location
        self.rating = rating

    @property
    def hotel_id(self):
        return self._hotel_id

    @property
    def rating(self):
        return self._rating

    @rating.setter
    def rating(self, value: float):
        if 0.0 <= value <= 5.0:
            self._rating = float(value)
        else:
            raise ValueError("Rating must be explicitly between 0.0 and 5.0")

    def __str__(self):
        return f"Hotel {self._hotel_id}: {self.name} | Loc: {self.location} | Rating: {self._rating}*"