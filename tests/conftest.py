import pytest

from src.file_handler import JSONSaver
from src.plane_data import Aeroplane


@pytest.fixture
def api_plane_data():
    return {'time': 1771286422, 'states': [
        ['851914', 'JAL255  ', 'Japan', 1771286419, 1771286419, 139.7965, 35.548, None, True, 5.4, 95.62, None, None,
         None, None, False, 0],
        ['ac498c', 'FDX6030 ', 'United States', 1771286420, 1771286421, 141.3274, 35.6679, 7033.26, False, 261.91,
         98.13, 9.75, None, 6995.16, '3113', False, 0],
        ['87455c', 'ANA53   ', 'Japan', 1771286421, 1771286421, 140.984, 40.9534, 11551.92, False, 242.23, 9.04, -6.18,
         None, 11209.02, '4605', False, 0],
        ['84d28e', 'SFJ73   ', 'Japan', 1771286227, 1771286227, 132.0776, 34.066, 6195.06, False, 180.46, 257.15,
         -15.61, None, 6377.94, '1747', False, 0],
        ['873378', 'ANA96   ', 'Japan', 1771286422, 1771286422, 138.1796, 34.6825, 7010.4, False, 271.47, 87.07, -0.33,
         None, 7040.88, '4656', False, 0],
        ['87339a', 'ANA761  ', 'Japan', 1771286269, 1771286269, 133.3969, 33.4335, 12184.38, False, 188.01, 218, 0,
         None, 12329.16, None, False, 0],
        ['8518d0', 'JAL231  ', 'Japan', 1771286421, 1771286422, 137.592, 35.3283, 7924.8, False, 196.41, 263.08, 0,
         None, 7909.56, '2106', False, 0],
        ['841b28', 'JJP641  ', 'Japan', 1771286412, 1771286417, 140.3909, 35.7853, None, True, 0.32, 59.06, None, None,
         None, None, False, 0],
        ['8733bc', 'ANA243  ', 'Japan', 1771286422, 1771286422, 139.8255, 35.4866, 2354.58, False, 125.65, 286.65,
         15.61, None, 2369.82, '4644', False, 0],
        ['8a05ab', 'GIA874  ', 'Indonesia', 1771286281, 1771286281, 139.7715, 35.5487, None, True, 0.64, 329.06, None,
         None, None, '7163', False, 0]]}


@pytest.fixture
def cast_to_object(api_plane_data):
    return Aeroplane.cast_to_object_list(api_plane_data)


@pytest.fixture
def json_saver():
    return JSONSaver('test_aero_data.json')
