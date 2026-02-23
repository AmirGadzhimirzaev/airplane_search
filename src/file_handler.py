import json
import os.path

from abc import ABC, abstractmethod

from src.plane_data import Aeroplane

ROOT_DIR = os.path.dirname(os.path.dirname(__file__))


class FileConnector(ABC):

    @abstractmethod
    def read_data_from_file(self):
        pass

    @abstractmethod
    def add_data_to_file(self, data: dict[str, str | float]):
        pass

    @abstractmethod
    def delete_data_form_file(self, data: dict[str, str | float]):
        pass


class JSONSaver(FileConnector):

    def __init__(self, filename: str = 'aeroplanes_data.json'):
        self.__filename = os.path.join(ROOT_DIR, 'data', filename)
        self.current_aero_data = []
        self.read_data_from_file()

    def read_data_from_file(self) -> None:
        """Метод читает данные из json-файла и добавляет в список self.current_aero_data"""

        if os.path.exists(self.__filename) and os.path.getsize(self.__filename) > 0:
            with open(self.__filename, encoding='utf-8') as f:
                self.current_aero_data.extend(json.load(f))

    def add_data_to_file(self, plane_data: dict[str, str | float]) -> None:
        """Метод записывает словарь с данными о самолет в json-файл """

        if plane_data not in self.current_aero_data:
            self.current_aero_data.append(plane_data)
        with open(self.__filename, 'w') as aero_data:
            json.dump(self.current_aero_data, aero_data, ensure_ascii=False, indent=4)

    def delete_data_form_file(self, plane_data: dict[str, str | float]) -> None:
        """Метод удаляет словарь из списка self.current_aero_data если он там есть"""

        if plane_data in self.current_aero_data:
            self.current_aero_data.remove(plane_data)
        with open(self.__filename, 'w') as aero_data:
            json.dump(self.current_aero_data, aero_data, ensure_ascii=False, indent=4)
