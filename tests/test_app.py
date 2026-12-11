
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from app import welcome, add_numbers


def test_welcome():
    assert welcome() == "Hello! My first DevOps project."


def test_add_numbers():
    assert add_numbers(2, 3) == 5

