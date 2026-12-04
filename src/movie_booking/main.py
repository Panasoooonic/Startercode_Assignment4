from movie_booking.booking_system import BookingSystem
from movie_booking.movie import Movie
from movie_booking.customer import Customer


def main():
    system = BookingSystem()
    movie = Movie("Ice Age", 20)
    customer = Customer("Alex", 25)

    print(f"Movie: {movie.title}, seats available: {movie.available_seats}")
    print(f"Customer: {customer.name}, age {customer.age} books 2 tickets...")

    result = system.book_ticket(customer, movie, 2)

    if result["success"]:
        print(f"{result['message']} ({result['tickets']} tickets)")
    else:
        print(f"Booking failed: {result['message']}")

    print(f"Seats remaining: {movie.available_seats}")


if __name__ == "__main__":
    main()