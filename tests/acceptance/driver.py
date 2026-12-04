from movie_booking.booking_system import BookingSystem
from movie_booking.movie import Movie
from movie_booking.customer import Customer

class BookingDriver:
    def __init__(self):
        self.system = BookingSystem()
        self.movie = None
        self.customer = None
        self.result = None

    def given_movie_with_seats(self, seats):
        self.movie = Movie("Test Movie", seats)

    def given_customer_aged(self, age):
        self.customer = Customer("Alex", age)

    def when_customer_books(self, qty):
        try:
            outcome = self.system.book_tickets(self.customer, self.movie, qty)
            self.result = "success" if outcome else "failure: rejected"
        except (AttributeError, TypeError):
            raise
        except Exception as e:
            self.result = f"failure: {e}"

    def booking_succeeded(self):
        return self.result == "success"

    def booking_failed(self):
        return self.result.startswith("failure")

    def seats_remaining(self):
        return self.movie.available_seats