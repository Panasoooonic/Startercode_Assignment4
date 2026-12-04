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
        seats_before = self.movie.available_seats   # use your real seats attribute
        try:
            outcome = self.system.YOUR_METHOD(self.customer, self.movie, qty)  # keep your working call
        except (AttributeError, TypeError):
            raise   # a bug in the test setup, not a business rule rejection
        except Exception as e:
            self.result = f"failure: {e}"
            return

        seats_after = self.movie.available_seats
        rejected = (
            outcome is False
            or (isinstance(outcome, str) and "success" not in outcome.lower())
            or seats_after != seats_before - qty
        )
        self.result = "failure: rejected" if rejected else "success"

    def booking_succeeded(self):
        return self.result == "success"

    def booking_failed(self):
        return self.result.startswith("failure")

    def seats_remaining(self):
        return self.movie.available_seats