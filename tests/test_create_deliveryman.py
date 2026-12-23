import requests
import json
from unittest.mock import Mock

class TestCreateDeliveryman:

def test_sucsess_create():
    POST   /api/v1/courier

    assert  == 201 Created

def test_twice_deliveryman(): 
    assert == "message": "Этот логин уже используется"

def test_wrong_create_without_login():


def test_wrong_create_without_password():

def test_wrong_create_without_firstName():