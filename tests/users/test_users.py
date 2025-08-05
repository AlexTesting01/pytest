import inspect
import pytest
import allure
from src.baseclasses.response import Response
from src.schemas.user import User


@pytest.mark.production
def test_geting_users_list(get_users, make_number):
    Response(get_users).assert_status_code(200).validate(User)
    # print(make_number)
    
    
@pytest.mark.production
@pytest.mark.skip('Issue opened')
def test_another():
    """
    Test true checking
    """
    assert 1==1
    
@pytest.mark.production
def test_another_2():
    assert 1==2   
   
@pytest.mark.development  
@pytest.mark.production  
@pytest.mark.parametrize('first_value, second_value, result', [(1,2,3),(-1,2,1),(-1,-2,-3),("a",-2,None)])   
def test_calculator(first_value, second_value, result, calculate):
    assert calculate(first_value,second_value) == result