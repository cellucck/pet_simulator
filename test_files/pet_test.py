import pytest
from data_files.pet import Pet
from parent_classes.items import Item

# Only testing pet.update_hunger because the methods
# for the other statuses are built the exact same way. 
# if hunger is working, the others should be also. 
def test_update_hunger():
    '''Test function generally'''
    test_pet = Pet('Reggie')
    start_hunger = test_pet.get_hunger()
    test_pet.update_hunger(-0.5)
    assert test_pet.get_hunger() == start_hunger - 0.5

def test_update_hunger_lowerbound():
    '''Check function for keeping status >= 0'''
    test_pet = Pet('Reggie')
    test_pet.update_hunger(-1)
    assert test_pet.get_hunger() == 0

def test_update_hunger_upperbound():
    '''Check function for keeping status <= 1'''
    test_pet = Pet('Reggie')
    test_pet.update_hunger(5)
    assert test_pet.get_hunger() == 1


def test_update_outfit_replaced_shirt():
    '''test function for shirt type'''
    test_pet = Pet('Reggie')
    item1 = Item('01', 'Tester Shirt', 5, 0, 0, 0,
                 True, 'Shirt', 'fake_path')
    replaced_item = test_pet.update_outfit(item1)
    assert test_pet.get_outfit()[0] == item1

def test_update_outfit_replaced_collar():
    '''test function for collar type'''
    test_pet = Pet('Reggie')
    item1 = Item('01', 'Tester Collar', 5, 0, 0, 0,
                 True, 'Collar', 'fake_path')
    replaced_item = test_pet.update_outfit(item1)
    assert test_pet.get_outfit()[1] == item1

def test_update_outfit_replaced_bracelet():
    '''Test function for bracelet item type'''
    test_pet = Pet('Reggie')
    item1 = Item('01', 'Tester Bracelet', 5, 0, 0, 0,
                 True, 'Bracelet', 'fake_path')
    replaced_item = test_pet.update_outfit(item1)
    assert test_pet.get_outfit()[2] == item1

def test_update_outfit_replaced_item():
    '''Ensures that the function is returning replaced item'''
    test_pet = Pet('Reggie')
    item1 = Item('01', 'Blue Shirt', 5, 0, 0, 0,
                    True, 'Shirt', 'fake_path')
    item2 = Item('01', 'Red Shirt', 5, 0, 0, 0,
                        True, 'Shirt', 'fake_path')
    test_pet.update_outfit(item1)
    replaced_item1 = test_pet.update_outfit(item2)
    assert replaced_item1 == item1


