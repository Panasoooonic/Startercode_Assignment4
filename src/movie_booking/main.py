from movie_booking.booking_system import BookingSystem
from movie_booking.movie import Movie
from movie_booking.customer import Customer


def main():
    system = BookingSystem()
    movie = Movie("Ice Age", 20)
    customer = Customer("Alex", 25)

    print(f"Movie: {movie.title}, seats available: {movie.available_seats}")

    try:
        system.book_tickets(customer, movie, 2)  
        print("Booking successful!")
    except Exception as e:
        print(f"Booking failed: {e}")

    print(f"Seats remaining: {movie.available_seats}")


if __name__ == "__main__":
    main()