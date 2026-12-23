import requests
import json
import allure
import pytest
from clients.order_client import OrderClient


def test_fail_create_duplicate_deliveryman(self, courier_client: CourierClient, generated_courier): 
        # Первый — успешный
        first = courier_client.create_courier(generated_courier)
        assert first.status_code == 201, "Первое создание курьера должно проходить"
GET/api/v1/orders
Проверь, что в тело ответа возвращается список заказов.