import pytest
import allure
import inspect
from random import randrange
from src.generators.player import Player
from db import Session
from src.generators.item_type_generator import ItemsTypeBuilder
import tables


@pytest.fixture()
def get_number():
    return randrange(1, 1000, 5)



def __calculate(a,b):
    if  isinstance (a, int) and isinstance(b, int):
        return a+b
    else:
        return None

@pytest.fixture
def calculate():
    return __calculate


@pytest.fixture
def make_number():
    # print("I'm getting number")
    number = randrange(1,1000,5)
    yield number
    # print(f"Number at home {number}")
    
@pytest.fixture
def get_player_generator():
    return Player()


@pytest.fixture
def get_db_session():
    session = Session()
    try:
        yield session
    finally:
        session.close()
        
        
def delete_test_data(session, table, filter_data):
    session.query(table).filter(filter_data).delete()
    session.commit()


@pytest.fixture
def get_delete_method():
    return delete_test_data


def add_methode(session, data):
    session.add(data)
    session.commit()
    
@pytest.fixture
def get_add_method():
    return add_methode

@pytest.fixture
def get_item_type_generator():
    return ItemsTypeBuilder()



@pytest.fixture()
def generate_item_type(get_item_type_generator, get_db_session, get_add_method, get_delete_method):
    item = tables.ItemType(**get_item_type_generator.build())
    get_add_method(get_db_session, item)
    yield item
    get_delete_method(get_db_session, tables.ItemType, tables.ItemType.item_id == item.item_id)

# Hook to run after each test
@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_call(item):
    outcome = yield  # Proceed with the test execution
    try:
        # Get the source code of the test function
        source_code = inspect.getsource(item.function)
        
        # Attach the source code to the Allure report
        allure.attach(source_code, name=f"Source: {item.nodeid}", attachment_type=allure.attachment_type.TEXT)
    except Exception as e:
        # Handle any exceptions if source code couldn't be fetched
        allure.attach(f"Could not retrieve source: {str(e)}", name=f"{item.nodeid}_source_error", attachment_type=allure.attachment_type.TEXT)