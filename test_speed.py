# test_speed.py
from speed import calculate_speed

def test_calculate_speed_normal():
    assert calculate_speed(150, 3) == 50

def test_calculate_speed_float():
    assert calculate_speed(45, 1.5) == 30

def test_calculate_speed_zero_time():
    assert calculate_speed(100, 0) == "Time cannot be zero"