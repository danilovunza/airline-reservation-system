"""
Airline Reservation System

Author: Danilo Vunza
Course: COSC 2436

Description:
A flight reservation system using
Object-Oriented Programming concepts.
"""


class Passenger:

    def __init__(
        self,
        passenger_id,
        name,
        passport_number
    ):

        self.passenger_id = passenger_id
        self.name = name
        self.passport_number = passport_number


class Flight:

    def __init__(
        self,
        flight_number,
        origin,
        destination,
        available_seats
    ):

        self.flight_number = flight_number
        self.origin = origin
        self.destination = destination
        self.available_seats = available_seats


class Ticket:

    def __init__(
        self,
        ticket_number,
        flight,
        seat_number
    ):

        self.ticket_number = ticket_number
        self.flight = flight
        self.seat_number = seat_number


class Reservation:

    def __init__(
        self,
        reservation_id,
        passenger,
        ticket
    ):

        self.reservation_id = reservation_id
        self.passenger = passenger
        self.ticket = ticket


class Airline:

    def __init__(self):

        self.flights = []

        self.reservations = []

        self.load_flights()

    def load_flights(self):

        self.flights.append(
            Flight(
                "LH441",
                "Houston",
                "Frankfurt",
                10
            )
        )

        self.flights.append(
            Flight(
                "UA120",
                "Houston",
                "Chicago",
                20
            )
        )

        self.flights.append(
            Flight(
                "DL550",
                "Houston",
                "Atlanta",
                15
            )
        )

    def display_flights(self):

        print("\nAVAILABLE FLIGHTS")

        print("-" * 70)

        for flight in self.flights:

            print(
                f"{flight.flight_number} | "
                f"{flight.origin} -> "
                f"{flight.destination} | "
                f"Seats: {flight.available_seats}"
            )

    def search_flight(
        self,
        flight_number
    ):

        for flight in self.flights:

            if (
                flight.flight_number.upper()
                ==
                flight_number.upper()
            ):

                print("\nFLIGHT FOUND")

                print(
                    f"Flight: "
                    f"{flight.flight_number}"
                )

                print(
                    f"Route: "
                    f"{flight.origin} -> "
                    f"{flight.destination}"
                )

                print(
                    f"Seats Available: "
                    f"{flight.available_seats}"
                )

                return flight

        print("\nFlight not found.")

        return None

    def book_flight(
        self,
        name,
        passport,
        flight_number,
        seat_number
    ):

        flight = self.search_flight(
            flight_number
        )

        if not flight:

            return

        if flight.available_seats <= 0:

            print(
                "\nNo seats available."
            )

            return

        passenger = Passenger(
            len(self.reservations) + 1,
            name,
            passport
        )

        ticket = Ticket(
            len(self.reservations) + 1000,
            flight,
            seat_number
        )

        reservation = Reservation(
            len(self.reservations) + 1,
            passenger,
            ticket
        )

        self.reservations.append(
            reservation
        )

        flight.available_seats -= 1

        print(
            "\nFlight booked successfully."
        )

        print(
            f"Reservation ID: "
            f"{reservation.reservation_id}"
        )

    def cancel_reservation(
        self,
        reservation_id
    ):

        for reservation in self.reservations:

            if (
                str(
                    reservation.reservation_id
                )
                ==
                reservation_id
            ):

                reservation.ticket.flight.available_seats += 1

                self.reservations.remove(
                    reservation
                )

                print(
                    "\nReservation cancelled."
                )

                return

        print(
            "\nReservation not found."
        )

    def view_reservations(self):

        print("\nRESERVATIONS")

        print("-" * 70)

        if len(self.reservations) == 0:

            print(
                "No reservations found."
            )

            return

        for reservation in self.reservations:

            print(
                f"Reservation ID: "
                f"{reservation.reservation_id}"
            )

            print(
                f"Passenger: "
                f"{reservation.passenger.name}"
            )

            print(
                f"Flight: "
                f"{reservation.ticket.flight.flight_number}"
            )

            print(
                f"Seat: "
                f"{reservation.ticket.seat_number}"
            )

            print("-" * 70)


def display_menu():

    print("\n" + "=" * 60)

    print("AIRLINE RESERVATION SYSTEM")

    print("=" * 60)

    print("1. Search Flights")

    print("2. View Flights")

    print("3. Book Flight")

    print("4. Cancel Reservation")

    print("5. View Reservations")

    print("6. Exit")

    print("=" * 60)


def main():

    airline = Airline()

    while True:

        display_menu()

        choice = input(
            "Select an option: "
        )

        if choice == "1":

            flight_number = input(
                "Flight Number: "
            )

            airline.search_flight(
                flight_number
            )

        elif choice == "2":

            airline.display_flights()

        elif choice == "3":

            name = input(
                "Passenger Name: "
            )

            passport = input(
                "Passport Number: "
            )

            flight_number = input(
                "Flight Number: "
            )

            seat_number = input(
                "Seat Number: "
            )

            airline.book_flight(
                name,
                passport,
                flight_number,
                seat_number
            )

        elif choice == "4":

            reservation_id = input(
                "Reservation ID: "
            )

            airline.cancel_reservation(
                reservation_id
            )

        elif choice == "5":

            airline.view_reservations()

        elif choice == "6":

            print(
                "\nThank you for using the system."
            )

            break

        else:

            print(
                "\nInvalid option."
            )


main()
