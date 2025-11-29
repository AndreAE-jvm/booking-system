# Состоит из нескольких классов:
# ✔ Класс Event
# Поля:
# ● id
# ● name
# ● date
# ● seats (например, словарь вида {1: "free", 2: "booked"})
# ✔ Класс Booking
# Поля:
# ● booking_id
# ● event_id
# ● seat_number
# ● username
# ✔ Класс BookingSystem
# Методы:
# ● add_event
# ● list_events
# ● get_event_by_id
# ● book_seat
# ● cancel_booking
# ● list_user_bookings
# ● save
# ● load
# Модель отвечает за хранение и бизнес-логику: проверки свободных мест, создание
# брони и т.д.

import uuid
import json



class Event:
    def __init__(self, event_id, name, date, seats):
        self.event_id = event_id
        self.name = name
        self.date = date
        # Создаем места: {1: "free", 2: "booked"}
        self.seats = {i: "free" for i in range(1, seats + 1)}

    def __str__(self):
        return f"ID: {self.event_id} | {self.name}| {self.date}|{self.seats}"

    def book_seat(self, seat_number):
        """Бронирует место если оно свободно"""
        if seat_number in self.seats and self.seats[seat_number] == "free":
            self.seats[seat_number] = "booked"
            return True
        return False

    def cancel_seat(self, seat_number):
        if seat_number in self.seats and self.seats[seat_number] == "booked":
            self.seats[seat_number] = "free"
            return True
        return False

    def get_available_seats(self):
        return [seat for seat, status in self.seats.items() if status == "free"]

    def to_dict(self):
        return {
            "event_id": self.event_id,
            "name": self.name,
            "date": self.date,
            "seats": self.seats
        }

    @classmethod
    def from_dict(cls, data):
        event = cls(data["event_id"], data["name"], data["date"], len(data["seats"]))
        event.seats = data["seats"]
        return event


class Booking:
    def __init__(self, booking_id, event_id, seat_number, username):
        self.booking_id = booking_id
        self.event_id = event_id
        self.seat_number = seat_number
        self.username = username

    def __str__(self):
        return f"Бронь(ID): {self.booking_id} | Событие: {self.event_id} | Место: {self.seat_number} | Пользователь: {self.username}"


    def to_dict(self):
        """Перевод объекта в словарь для сохранения"""
        return {
            "booking_id": self.booking_id,
            "event_id": self.event_id,
            "seat_number": self.seat_number,
            "username": self.username,
        }

    @classmethod
    def from_dict(cls, data):
        """Создает объект из словаря"""
        return cls(data["booking_id"], data["event_id"], data["seat_number"], data["username"])

class BookingSystem:
    def __init__(self):
        self.bookings = {}
        self.events = {}

    def add_event(self, name, date, seats=20):
        event_id = str(uuid.uuid4())[:6]  # 6 символов
        self.events[event_id] = Event(event_id, name, date, seats)
        return event_id

    def list_events(self):
        """Возвращает список всех мероприятий"""
        return list(self.events.values())

    def get_event_by_id(self, event_id):
        """Возвращает мероприятие по ID"""
        return self.events.get(event_id)

    def get_available_seats(self, event_id):
        event = self.get_event_by_id(event_id)
        if event:
            return event.get_available_seats()
        return []

    def book_seat(self, event_id, seat_number, username):
        """Бронирует место на мероприятии"""
        event = self.get_event_by_id(event_id)
        if not event or not event.book_seat(seat_number):
            return False, "Место не найдено или уже занято"

        # Создаем бронь
        booking_id = str(uuid.uuid4())[:8]
        self.bookings[booking_id] = Booking(booking_id, event_id, seat_number, username)

        return True, booking_id

    def cancel_booking(self, booking_id):
        """Отменяет бронирование"""
        booking = self.bookings.get(booking_id)
        if not booking:
            return False, "Бронь не найдена" #  вернуть кортеж

        event = self.get_event_by_id(booking.event_id)
        if event:
            event.cancel_seat(booking.seat_number)

        del self.bookings[booking_id]
        return True, "Бронь отменена" #  вернуть кортеж

    def list_user_bookings(self, username=None):
        """Возвращает все бронирования пользователя"""
        return [b for b in self.bookings.values() if b.username == username]

    def save(self, filename="bookings_data.json"):
        try:
            data = {
                "events": {k: v.to_dict() for k, v in self.events.items()},
                "bookings": {k: v.to_dict() for k, v in self.bookings.items()}
            }
            with open(filename, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=2, ensure_ascii=False)
            return True, "Данные сохранены" # вернуть кортеж
        except Exception as e:
            return False, f"Ошибка: {e}" #  вернуть кортеж

    def load(self, filename="bookings_data.json"):
        """Загружает данные из файла"""
        try:
            with open(filename, 'r', encoding='utf-8') as f:
                data = json.load(f)

            self.events = {k: Event.from_dict(v) for k, v in data.get("events", {}).items()}
            self.bookings = {k: Booking.from_dict(v) for k, v in data.get("bookings", {}).items()}
            return True, "Данные загружены"
        except FileNotFoundError:
            return False, "Файл не найден"
        except Exception as e:
            return False, f"Ошибка: {e}"