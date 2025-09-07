import pytest 
from employee import Employee as E

##  11-3. Employee:

# def test_give_default_raise():
#     """A function to test if Employee instance accepts and increments salary by default raise"""
#     employee = E('aditya', 'salian', 10_000)
#     employee.give_raise()
#     assert employee.ann_salary == 10_000 + 5_000  ## 5_000 default raise

# def test_give_custom_raise():
#     """A function to test if Employee instance accepts and increments salary by a custom raise"""
#     employee = E('akila', 'singh', 21_000)
#     employee.give_raise(7_000)
#     assert employee.ann_salary == 21_000 + 7_000
@pytest.fixture
def employee():
    employee = E('aditya', 'salian', 10_000)
    return employee

def test_give_default_raise(employee):
    """A function to test if Employee instance accepts and increments salary by default raise"""
    employee.give_raise()
    assert employee.ann_salary == 10_000 + 5_000  ## 5_000 default raise

def test_give_custom_raise(employee):
    """A function to test if Employee instance accepts and increments salary by a custom raise"""
    employee.give_raise(7_000)
    assert employee.ann_salary == 10_000 + 7_000