import pytest
from tests.acceptance.driver import BookingDriver

@pytest.fixture
def app():
    return BookingDriver()

# SUCCESS 1
def test_successful_booking(app):
    app.given_movie_with_seats(20)
    app.given_customer_aged(25)
    app.when_customer_books(2)
    
    assert app.booking_succeeded() # Then the booking is successful, and 18 seats remain
    assert app.seats_remaining() == 18

# SUCCESS 2
def test_booking_all_remaining_seats(app):
    app.given_movie_with_seats(5)
    app.given_customer_aged(30)
    app.when_customer_books(5)
    assert app.booking_succeeded()
    assert app.seats_remaining() == 0

# FAILURE 1 underage
def test_underage_customer_rejected(app):
    app.given_movie_with_seats(20)
    app.given_customer_aged(12)
    app.when_customer_books(2)
    assert app.booking_failed()
    assert app.seats_remaining() == 20

# FAILURE 2 zero tickets
def test_zero_tickets_rejected(app):
    app.given_movie_with_seats(20)
    app.given_customer_aged(25)
    app.when_customer_books(0)
    assert app.booking_failed()

# FAILURE 3 more than available
def test_more_than_available_rejected(app):
    app.given_movie_with_seats(3)
    app.given_customer_aged(25)
    app.when_customer_books(5)
    assert app.booking_failed()
    assert app.seats_remaining() == 3

# FAILURE 4 sold out
def test_sold_out_movie_rejected(app):
    app.given_movie_with_seats(0)
    app.given_customer_aged(25)
    app.when_customer_books(1)
    assert app.booking_failed()