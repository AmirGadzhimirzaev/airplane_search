from src.api import APIAdapter
from src.auxiliary_functions import get_filtered_aeroplanes, get_aeroplanes_by_altitude, get_sorted_aeroplanes, \
    get_top_aeroplanes, print_aeroplanes, get_plane_reg_country, get_data_saved
from src.file_handler import JSONSaver
from src.plane_data import Aeroplane

api = APIAdapter()


def user_interaction() -> None:
    """Функция для взаимодействия с пользователем"""

    country = input("Введите название страны: ")
    api.get_aeroplanes(country)
    aeroplanes = Aeroplane.cast_to_object_list(api.aeroplanes)
    reg_country_list = get_plane_reg_country(aeroplanes)
    print(f"В данном регионе находятся самолеты следующих стран: {reg_country_list}")

    filter_words = input("Введите название стран по стране регистрации ('all' - самолеты всех стран): ").split()
    altitude_range = input("Введите диапазон высот полета (прим. 100 - 1000): ")
    top_n = int(input("Введите количество самолетов для вывода в топ N: "))


    filtered_aeroplanes = get_filtered_aeroplanes(aeroplanes, filter_words)

    ranged_aeroplanes = get_aeroplanes_by_altitude(filtered_aeroplanes, altitude_range)

    sorted_aeroplanes = get_sorted_aeroplanes(ranged_aeroplanes)

    top_aeroplanes = get_top_aeroplanes(sorted_aeroplanes, top_n)

    print_aeroplanes(top_aeroplanes)

    if len(top_aeroplanes) > 0:

        request_save_to_json = int('Хотите сохранить в json-файл (y/n): ')

        if request_save_to_json == 'y':

            get_data_saved(top_aeroplanes)



if __name__ == '__main__':
    user_interaction()
