from datetime import datetime
from random import uniform


def split_time(minutes: int, block: int, cofee_break: int) -> dict:
    """
     Разбить время minutes на рабочие блоки block c перерывами между ними cofee_break 
    
     Args:
        minutes (int): Общее количество минут.
        block (int): Желаемая длина одного рабочего блока.
        cofee_break (int): Продолжительность одного рабочего блока.
     Returns:
        dict :сколько получилось полных блоков; сколько минут осталось; сколько времени займут перерывы; короткий список этапов по порядку.
    
    """
    return {
        "succes": True,
        "minutes": minutes < 1440,
        "block": block,
        "cofee_break": cofee_break,


    }

# Пример хорошей функции
def get_weather(city: str, day: str) -> dict: # city: str - значит, что city будет принимать только str; -> dict - значит, что функция будет возвращать dict
    # Google-style docstring
    """
    Получить погоду в городе city на день day.

    Args:
        city (str): Название города.
        day (str): Дата в формате "DD.MM.YYYY".

    Returns:
        dict: Информация о погоде.
    """
    # Возврат значения функции, который будет понятен LLM
    # Будем возвращать JSON

    return {
        "success": True, # LLM поймет, что функция отработала успешно
        "city": city,
        "day": day,
        "temperature": round(uniform(-20, 20), 1) # Возвращает случайное число от -20 до 20
    }

def get_current_date() -> dict:
    """
    Получить текущую дату.

    Returns:
        dict: Информация о текущей дате.
    """
    return {
        "success": True,
        "date": datetime.now().strftime("%d.%m.%Y")
    }