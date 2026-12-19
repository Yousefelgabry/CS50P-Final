import pytest 
import pyfiglet
import datetime
from project import validate
from project import current_time
from project import return_formated

def test_validate():
    validate("https://www.kaggle.com/datasets/boruikang/santa-2026-leaderboard-and-baseline-intel",r"https?://(?:www\.)?kaggle\.com/datasets/[a-zA-Z0-9_-]+/[a-zA-Z0-9_-]+") == True
def test_return_formated():
    assert return_formated("Hello") == pyfiglet.Figlet(font="slant").renderText("Hello")
def test_current_time():
    assert current_time == datetime.datetime.now
