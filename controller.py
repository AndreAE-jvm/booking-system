# 🎯 Controller
# Задачи:
# ● вывод меню пользователю
# ● получение выбора действия
# ● вызов соответствующих методов модели
# ● обновление интерфейса через View

from view import BookingView
from model import BookingSystem


class BookingController:
    def __init__(self, booking_system, view):
        self.booking_system = booking_system
        self.view = view
        self._create_samples()

    def run(self):
        self.view.display_message("Добро пожаловать!")

        while True:
            self.view.display_menu()
            choice = self.view.get_user_choice()

            if choice == 7:
                self.view.display_message("До свидания!")
                break
            elif choice == 1:
                self.show_events()
            elif choice == 2:
                self.book()
            elif choice == 3:
                self.cancel()
            elif choice == 4:
                self.my_bookings()
            elif choice == 5:
                self.save()
            elif choice == 6:
                self.load()
            else:
                self.view.display_error("Неверный выбор")

    def _create_samples(self):
        events = [
            ("Концерт", "2025-12-20", 30),
            ("Рок-фестиваль", "2025-12-25", 20),
            ("Театр", "2025-12-30", 10),
        ]
        for name, date, seats in events:
            self.booking_system.add_event(name, date, seats)

    def show_events(self):
        events = self.booking_system.list_events()
        self.view.display_events(events)

    def book(self):
        self.show_events()
        event_id, user = self.view.get_booking_data()

        seats = self.booking_system.get_available_seats(event_id)
        if not seats:
            self.view.display_error("Мероприятие не найдено")
            return

        self.view.display_seats(seats)

        seat = self.view.get_seat_number()
        if seat < 1:
            self.view.display_error("Неверный номер")
            return

        ok, res = self.booking_system.book_seat(event_id, seat, user)
        if ok:
            self.view.display_message(f"Место {seat} забронировано! ID: {res}")
        else:
            self.view.display_error(res)

    def cancel(self):
        booking_id = self.view.get_booking_id()
        ok, msg = self.booking_system.cancel_booking(booking_id)

        if ok:
            self.view.display_message(msg)
        else:
            self.view.display_error(msg)

    def my_bookings(self):
        user = self.view.get_username()
        bookings = self.booking_system.list_user_bookings(user)
        self.view.display_bookings(bookings)

    def save(self):
        ok, msg = self.booking_system.save()
        self.view.display_message(msg) if ok else self.view.display_error(msg)

    def load(self):
        ok, msg = self.booking_system.load()
        self.view.display_message(msg) if ok else self.view.display_error(msg)

