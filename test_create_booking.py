import pytest
from constants import BASE_URL

class TestBookings:
    def test_create_booking(self, auth_session, booking_data, updated_booking_data):
        # Создаём бронирование
        create_booking = auth_session.post(f"{BASE_URL}/booking", json=booking_data)
        assert create_booking.status_code == 200, "Ошибка при создании брони"

        booking_id = create_booking.json().get("bookingid")
        assert booking_id is not None, "Идентификатор брони не найден в ответе"
        assert create_booking.json()["booking"]["firstname"] == booking_data["firstname"], "Заданное имя не совпадает"
        assert create_booking.json()["booking"]["totalprice"] == booking_data["totalprice"], "Заданная стоимость не совпадает"

        # Проверяем, что бронирование можно получить по ID
        get_booking = auth_session.get(f"{BASE_URL}/booking/{booking_id}")
        assert get_booking.status_code == 200, "Бронь не найдена"
        assert get_booking.json()["lastname"] == booking_data["lastname"], "Заданная фамилия не совпадает"

        # Частично меняем информацию о бронировании
        patch_data = {
            "firstname": "Jane",  # Изменяем имя
            "additionalneeds": "Lunch"  # Изменяем доп. потребности
        }

        patch_response = auth_session.patch(f"{BASE_URL}/booking/{booking_id}", json=patch_data)
        assert patch_response.status_code == 200

        get_response = auth_session.get(f"{BASE_URL}/booking/{booking_id}")
        assert get_response.status_code == 200

        final_booking = get_response.json()
        assert final_booking["firstname"] == patch_data["firstname"], "Имя должно измениться"
        assert final_booking["additionalneeds"] == patch_data["additionalneeds"], "Пожелания должны измениться"
        assert final_booking["lastname"] == booking_data["lastname"], "Фамилия не должна измениться"
        assert final_booking["totalprice"] == booking_data["totalprice"], "Цена не должна измениться"
        assert final_booking["depositpaid"] == booking_data["depositpaid"], "Depositpaid не должен измениться"
        assert final_booking["bookingdates"] == booking_data["bookingdates"], "Даты не должны измениться"

        # Полностью меняем информацию о бронировании

        put_response = auth_session.put(f"{BASE_URL}/booking/{booking_id}", json=updated_booking_data)
        assert put_response.status_code == 200

        get_response = auth_session.get(f"{BASE_URL}/booking/{booking_id}")
        assert get_response.status_code == 200

        final_booking = get_response.json()

        assert final_booking["firstname"] == updated_booking_data["firstname"], "Имя должно обновиться"
        assert final_booking["lastname"] == updated_booking_data["lastname"], "Фамилия должна обновиться"
        assert final_booking["totalprice"] == updated_booking_data["totalprice"], "Цена должна обновиться"
        assert final_booking["depositpaid"] == updated_booking_data["depositpaid"], "Наличие депозита должно обновиться"
        assert final_booking["bookingdates"]["checkin"] == updated_booking_data["bookingdates"][
            "checkin"], "Дата заезда должна обновиться"
        assert final_booking["bookingdates"]["checkout"] == updated_booking_data["bookingdates"][
            "checkout"], "Дата выезда должна обновиться"
        assert final_booking["additionalneeds"] == updated_booking_data[
            "additionalneeds"], "Требования должны обновиться"


        # Удаляем бронирование
        deleted_booking = auth_session.delete(f"{BASE_URL}/booking/{booking_id}")
        assert deleted_booking.status_code == 201, "Бронь не удалилась"

        # Проверяем, что бронирование больше недоступно
        get_booking = auth_session.get(f"{BASE_URL}/booking/{booking_id}")
        assert get_booking.status_code == 404, "Бронь не удалилась"



