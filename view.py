# 🎯 View
# Должно включать:
# ● интерфейс меню
# ● отображение событий
# ● отображение доступных мест
# ● отображение ошибок
# ● ввод id события, имени пользователя, места
# View не знает о логике бронирования — оно только показывает и принимает
# данные.


class BookingView:
    def display_menu(self):
        print(f"Меню:\n"
              "1. Просмотреть мероприятия\n"
              "2. Забронировать место\n"
              "3. Отменить бронь\n"
              "4. Мои бронирования\n"
              "5. Сохранить данные\n"
              "6. Загрузить данные\n"
              "7. Выход")

    def get_user_choice(self):
        return int(input("Выберете пункт меню: \n"))

    def get_booking_data(self):
        """Получает данные для бронирования"""
        event_id = input("ID мероприятия: ")
        username = input("Ваше имя: ")
        return event_id, username

    def get_seat_number(self):
        return int(input("Номер места: \n"))

    def get_booking_id(self):
        return input("ID бронирования: \n")

    def get_username(self):
        return input("Ваше имя: \n")

    def display_events(self, events):
        if not events:
            print("Нет мероприятий")
        else:
            print("\nМЕРОПРИЯТИЯ (скопируйте ID для брони): \n")
            for event in events:
                print(f"* {event}")

    def display_seats(self, seats):
        if seats:
            print(f"Свободные места: {', '.join(str(s) for s in seats)}")
        else:
            print("Нет свободных мест")

    def display_bookings(self, bookings):
        if not bookings:
            print("Бронирований нет")
        else:
            print("\nВАШИ БРОНИРОВАНИЯ:")
            for booking in bookings:
                print(f" {booking}")

    def display_message(self, message):
        print(message)

    def display_error(self, error):
        print(f"\nОшибка: {error}")
