"""Генерация данных для теста."""

from faker import Faker

fake = Faker()

NAME = fake.first_name()
PASSWORD = fake.password()
EMAIL = fake.email()