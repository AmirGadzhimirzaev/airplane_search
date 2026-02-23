class Aeroplane:
    __slots__ = ('callsign', 'reg_country', 'velocity', 'altitude')

    def __init__(self, callsign, reg_country, velocity, altitude):
        self.callsign = Aeroplane.__validate_data(callsign)
        self.reg_country = Aeroplane.__validate_data(reg_country)
        self.velocity = Aeroplane.__validate_data(velocity)
        self.altitude = Aeroplane.__validate_data(altitude)

    @staticmethod
    def __validate_data(data):
        if not isinstance(data, (str, float, int)) or data in ['', 'null', None]:
            return 0
        return data

    @classmethod
    def cast_to_object_list(cls, data_to_obj) -> list['Aeroplane']:
        """Преобразование набора данных в список объектов"""

        objects_list = []
        for item in Aeroplane.plane_data_filter(data_to_obj):
            objects_list.append(cls(*item))

        return objects_list

    @staticmethod
    def plane_data_filter(data_to_filter):
        filtered_data = []

        for item in data_to_filter.get('states'):
            filtered_item = []
            for index, value in enumerate(item):
                if index in [1, 2, 7, 9]:
                    filtered_item.append(value)

            filtered_data.append(filtered_item)
        return filtered_data

    def plane_data_to_dict(self):
        return {
            'callsign': self.callsign,
            'reg_country': self.reg_country,
            'velocity': self.velocity,
            'altitude': self.altitude,
        }

    def __lt__(self, other):
        if not isinstance(other, Aeroplane):
            return NotImplemented
        return self.altitude < other.altitude

    def __gt__(self, other):
        if not isinstance(other, Aeroplane):
            return NotImplemented
        return self.altitude > other.altitude

    def __eq__(self, other):
        if not isinstance(other, Aeroplane):
            return NotImplemented
        return self.altitude == other.altitude

    def __ne__(self, other):
        if not isinstance(other, Aeroplane):
            return NotImplemented
        return self.altitude != other.altitude
