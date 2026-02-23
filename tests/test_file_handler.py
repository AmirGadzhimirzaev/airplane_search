def test_add_aeroplane(cast_to_object, json_saver):
    test_plane_0 = cast_to_object[0].plane_data_to_dict()
    test_plane_1 = cast_to_object[1].plane_data_to_dict()
    test_plane_2 = cast_to_object[2].plane_data_to_dict()
    test_plane_3 = cast_to_object[3].plane_data_to_dict()
    json_saver.add_data_to_file(test_plane_0)
    json_saver.add_data_to_file(test_plane_1)
    json_saver.add_data_to_file(test_plane_2)
    json_saver.add_data_to_file(test_plane_3)
    json_saver.delete_data_form_file(test_plane_3)

    assert json_saver.current_aero_data[0]['callsign'] == 'JAL255  '
    assert json_saver.current_aero_data[1]['callsign'] == 'FDX6030 '
    assert json_saver.current_aero_data[2]['callsign'] == 'ANA53   '

    assert len(json_saver.current_aero_data) == 3
