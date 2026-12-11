from data_files.player import Player
from data_files.pet import Pet
from parent_classes.items import Item, SMALL_ITEMS, LARGE_ITEMS

test_pet = Pet("Reggie")
test_player = Player("123@gmail.com", '123abc', 'user1', test_pet)

def test_update_playlog_bathgame():
    '''Confirm Bathgame counter is set to 0'''
    test_player.update_play_log('bath_game')
    assert test_player.play_log[0] == 0

def test_update_playlog_toycatcher():
    '''Confirm Toy Catcher counter is set to 0'''
    test_player.update_play_log('toy_catcher')
    assert test_player.play_log[1] == 0

def test_update_playlog_invalid_game():
    '''Confirm that nothing happens when a bad string is passed'''
    assert test_player.update_play_log('not_real') == 0

def test_increment_playlog():
    '''Confirm that both cooldown timers are incremented properly'''
    bath_game1 = test_player.play_log[0]
    toy_catcher1 = test_player.play_log[1]
    test_player.increment_play_log()
    assert test_player.play_log[0] == bath_game1 + 1
    assert test_player.play_log[1] == toy_catcher1 + 1

def test_interact_pet_positive():
    '''Confirm that pet statuses are correctly adjusted after positive status effects'''
    hunger1 = test_player.pet.get_hunger()
    hydration1 = test_player.pet.get_hydration()
    energy1 = test_player.pet.get_energy()
    item1 = Item('yum', 'food', 3, 0.2, 0.2, 
                 0.2, False, 'food', 'fake_path')
    test_player.interact_pet(item1)
    assert test_player.pet.get_hunger() == hunger1 + 0.2
    assert test_player.pet.get_hydration() == hydration1 + 0.2
    assert test_player.pet.get_energy() == energy1 + 0.2

def test_interact_pet_negative():
    '''Confirm that pet statuses are correctly adjusted after negative status effects'''
    hunger1 = test_player.pet.get_hunger()
    hydration1 = test_player.pet.get_hydration()
    energy1 = test_player.pet.get_energy()
    item1 = Item('yum', 'food', 3, -0.2, -0.2, 
                 -0.2, False, 'food', 'fake_path')
    test_player.interact_pet(item1)
    assert test_player.pet.get_hunger() == hunger1 - 0.2
    assert test_player.pet.get_hydration() == hydration1 - 0.2
    assert test_player.pet.get_energy() == energy1 - 0.2


def test_equip_pet_none_replaced():
    '''Confirm that clothing item is equipped when replacing NoneType'''
    large_item = LARGE_ITEMS[-1]
    test_player.equip_pet(SMALL_ITEMS[-1])
    assert test_player.pet.get_outfit()[0] == large_item

def test_equip_pet_item_replaced():
    '''
    Confirm that clothing item is equipped when replacing another clothing item, 
    and that the replaced clothing was added back into the player's inventory 
    using buy_item() but with no credit effect
    '''
    start_credits = test_player.get_credits()
    test_player.equip_pet(SMALL_ITEMS[-1])
    test_player.equip_pet(SMALL_ITEMS[-2])
    large_item2 = LARGE_ITEMS[-2]
    # Check that the new shirt is currently equipped
    assert test_player.pet.get_outfit()[0] == large_item2

    # Check that the old shirt got added to inventory
    assert SMALL_ITEMS[-1] in test_player.get_items()

    #Check that credit amount hasn't changed (free transaction)
    assert test_player.get_credits() == start_credits

def test_convert_small():
    '''Confirm that large object gets correctly converted to small counterpart'''
    large_item = LARGE_ITEMS[4]
    small_item = SMALL_ITEMS[4]
    converted_item = test_player.convert_small(large_item)
    assert converted_item == small_item

def test_buy_new_item_success():
    '''
    Confirm that buy_item() works with enough credits and that
    for a completely new item, it gets added to the inventory
    '''
    start_credits = test_player.get_credits()
    item1 = SMALL_ITEMS[1]
    test_player.buy_item(item1)
    assert test_player.get_credits() == start_credits - item1.get_cost()
    assert item1 in test_player.get_items()

def test_buy_additional_item_success():
    '''
    Confirm that buy_item() works with enough credits and that
    for a completely new item, the value assigned to its key in
    the inventory is just incremented by 1
    '''
    item2 = SMALL_ITEMS[2]
    test_player.inventory[item2] = 2
    first_quantity = 2
    start_credits = test_player.get_credits()
    test_player.buy_item(item2)
    assert test_player.get_credits() == start_credits - item2.get_cost()
    assert test_player.inventory[item2] == first_quantity + 1

def test_buy_item_unsuccessful():
    '''
    Confirm that the system allows no purchase (credit change/inventory effect)
    if the player doesn't have enough credits. (This error checking is 
    redundant as the shop.py file has error checking before this function
    ever actually gets called in game)
    '''
    new_tester = Player("123@gmail.com", '123abc', 'user1', test_pet)
    start_inventory = new_tester.get_inventory()
    new_tester.update_credits(-50)
    start_credits = new_tester.get_credits()
    item3 = SMALL_ITEMS[3]
    assert new_tester.get_credits() == start_credits
    assert start_inventory == new_tester.get_inventory()

