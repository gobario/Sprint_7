class CourierData:
    LOGIN = "test_login_12345"
    PASSWORD = "test_password_12345"
    FIRST_NAME = "Dmitrii"

    @staticmethod
    def courier_body(login=LOGIN, password=PASSWORD, first_name=FIRST_NAME):
        return {
            "login": login,
            "password": password,
            "firstName": first_name
        }


class OrderData:
    BASE_ORDER = {
        "firstName": "Naruto",
        "lastName": "Uchiha",
        "address": "Konoha, 142 apt.",
        "metroStation": 4,
        "phone": "+7 800 355 35 35",
        "rentTime": 5,
        "deliveryDate": "2026-06-06",
        "comment": "Saske, come back to Konoha"
    }