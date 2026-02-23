from src.auxiliary_functions import get_filtered_aeroplanes, get_aeroplanes_by_altitude, get_sorted_aeroplanes, \
    get_top_aeroplanes, get_plane_reg_country, print_aeroplanes, get_data_saved


def test_filter_aeroplanes(cast_to_object):
    assert get_filtered_aeroplanes(cast_to_object, ['Indonesia']) == [cast_to_object[9], ]
    assert len(get_filtered_aeroplanes(cast_to_object, ['all'])) == 10


def test_get_aeroplanes_by_altitude(cast_to_object):
    assert len(get_aeroplanes_by_altitude(cast_to_object, '200 - 300')) == 3


def test_get_sorted_aeroplanes(cast_to_object):
    assert [x.altitude for x in get_sorted_aeroplanes(cast_to_object)] == [271.47, 261.91, 242.23, 196.41, 188.01,
                                                                           180.46, 125.65, 5.4, 0.64, 0.32]


def test_get_top_aeroplanes(cast_to_object):
    assert len(get_top_aeroplanes(get_sorted_aeroplanes(cast_to_object), 5)) == 5
    assert [x.altitude for x in get_top_aeroplanes(get_sorted_aeroplanes(cast_to_object), 5)] == [271.47, 261.91,
                                                                                                        242.23, 196.41,
                                                                                                                188.01]


def test_get_plane_reg_country(cast_to_object):
    assert set(get_plane_reg_country(cast_to_object).split(', ')) == {'Indonesia', 'Japan', 'United States'}


def test_get_data_saved(cast_to_object):
    assert get_data_saved(cast_to_object)


def test_print_aeroplanes(cast_to_object, capsys):
    print_aeroplanes([cast_to_object[0], ])
    captured = capsys.readouterr()
    assert captured.out == 'Позывной: JAL255  ,    Высота: 5.4,   Скорость: 0,    Страна регистрации: Japan\n'
