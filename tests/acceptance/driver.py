from movie_booking.booking_system import BookingSystem
from movie_booking.movie import Movie
from movie_booking.customer import Customer


class BookingDriver:
    """Application Driver: the only place that knows how the app works."""

    def __init__(self):
        self.system = BookingSystem()
        self.movie = None
        self.customer = None
        self.response = None

    # ---- Given ----
    def given_movie_with_seats(self, seats):
        self.movie = Movie("Test Movie", seats)

    def given_customer_aged(self, age):
        self.customer = Customer("Alex", age)

    # ---- When ----
    def when_customer_books(self, qty):
        self.response = self.system.book_ticket(self.customer, self.movie, qty)

    # ---- Then ----
    def booking_succeeded(self):
        return self.response["success"] is True

    def booking_failed(self):
        return self.response["success"] is False

    def failure_message(self):
        return self.response["message"]

    def seats_remaining(self):
        return self.movie.available_seats