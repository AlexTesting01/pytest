import pytest
from src.enums.user_enums import Statusses
from src.generators.player_localization import PlayerLocalization
import pytest.tables as tables


@pytest.mark.parametrize('status', Statusses.list())
def test_something(status, get_player_generator):
    print(get_player_generator.set_status(status).build())
    
    
@pytest.mark.parametrize('balance',[
    '100',
    '0',
    '-10'
])
def test_something1(balance, get_player_generator):
    print(get_player_generator.set_balance(balance).build())
    
    
@pytest.mark.parametrize('delete_key',[
    'account_status',
    'balance',
    'avatar',
    'localize'
])
def test_something2(delete_key, get_player_generator):
    object_to_send = get_player_generator.reset().build()
    del object_to_send[delete_key]
    print(object_to_send)


@pytest.mark.parametrize('localizations', [
    'en_US',
    'ru_RU',
    'fr_FR', 
    'de_DE',
    'es_ES'
])
def test_something3(get_player_generator, localizations):
    object_to_send = get_player_generator.update_inner_value(['localize', localizations], PlayerLocalization("fr_FR").set_number(10).build()).build()
    print(object_to_send)
    
    
def test_get_data_films(get_db_session):
    data =  get_db_session.query(tables.Films).first()
    print(data.film_id, data.title)
    
    
def test_get_data_item_type(get_db_session, get_delete_method):
    get_delete_method(get_db_session, tables.ItemType, tables.ItemType.item_id == 1)
    
    
def test_add_test_data(get_db_session, get_add_method, get_item_type_generator):
    item = tables.ItemType(**get_item_type_generator.build())
    get_add_method(get_db_session, item)
    
    
def test_add_test_data2(generate_item_type):
    print(generate_item_type.item_id)