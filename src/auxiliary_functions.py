from src.file_handler import JSONSaver
from src.plane_data import Aeroplane


def get_filtered_aeroplanes(aeroplanes: list[Aeroplane], filter_words: list[str]) -> list[Aeroplane]:
    """Функция фильтрует самолеты по стране регистрации"""
    if 'all' not in filter_words:
        return list(filter(lambda x: x.reg_country in filter_words, aeroplanes))

    return aeroplanes


def get_aeroplanes_by_altitude(aeroplanes: list[Aeroplane], altitude_range: str) -> list[Aeroplane]:
    """Функция фильтрует самолеты по диапазону высот"""

    alt_range = altitude_range.strip().split('-')
    return list(filter(lambda x: int(alt_range[0]) <= x.altitude <= int(alt_range[1]), aeroplanes))


def get_sorted_aeroplanes(ranged_aeroplanes: list[Aeroplane]) -> list[Aeroplane]:
    """Функция сортирует самолеты по высоте от большего к меньшему"""

    return sorted(ranged_aeroplanes, reverse=True, key=lambda x: x.altitude)


def get_top_aeroplanes(sorted_aeroplanes: list[Aeroplane], top_n: int) -> list[Aeroplane]:
    """Функция возвращает топ-N самолетов"""

    return sorted_aeroplanes[0:top_n]


def get_plane_reg_country(aeroplanes: list[Aeroplane]) -> str:
    """Функция возвращает страны регистраций самолетов"""

    return ', '.join(set([x.reg_country for x in aeroplanes]))


def get_data_saved(data_to_json: list[Aeroplane]) -> None:
    """Функция принимает список самолетов и сохраняет в файл"""

    for data in data_to_json:
        JSONSaver().add_data_to_file(data.plane_data_to_dict())


def print_aeroplanes(top_aeroplanes: list[Aeroplane]) -> None:
    """Функция печатает данные самолета в консоль"""

    for data in top_aeroplanes:
        print(
            f'Позывной: {data.callsign},    '
            f'Высота: {data.altitude},   '
            f'Скорость: {data.velocity},    '
            f'Страна регистрации: {data.reg_country}')
