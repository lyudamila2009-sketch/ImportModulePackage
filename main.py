from application.salary import calculate_salary
from application.db.people import get_employees
from datetime import datetime
import emoji

def get_emoji():
    result = emoji.emojize('Python is :thumbs_up:')
    print(result)
    print(emoji.emojize("Python is fun :red_heart:", variant="emoji_type"))


if __name__ == '__main__':
    calculate_salary()
    get_employees()
    now = datetime.now()
    print(f"Текущее время:{now}\n"
          f"--------------------------------------")
    get_emoji()

