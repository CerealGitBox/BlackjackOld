import random
import time
import re
from colorama import Fore #for bragging rights stuff

def clear():
  print("\033c", end="")

bank = [0]
bought_items = ['Nothing']
bought_perks = ['Nothing']

bet = [0]
clear()
print("Welcome to Cereal's Blackjack!")
print("Made with 100% human tears, AI free!\n")

# QUIT MENU
def quit_menu():
  print('Are you sure you want to quit? (y/n)')
  print('All unsaved data will be lost!')
  quit_ans = input()

  if quit_ans == 'y':
    clear()
    print('Shutting down...')
    exit()
  elif quit_ans == 'n':
    clear()
    main_menu()
  else:
    clear()
    print('Please enter a valid command.\n')
    quit_menu()

# START SCREEN
def start_screen():
  print('Please choose an option:')
  print('- Buy 100 credits (100)')
  print('- Read the rules (rules)')
  start_ans = input()

  if start_ans == '100':
    clear()
    bank[0] = 1000000000000
    print('100 credits added to bank!\n')
    main_menu()
  elif start_ans == 'rules':
    clear()
    print('Your goal is to get as close to 21 as possible without going over (busting).\n'
    'Place your bet at the start of a round.\n'
    'You can hit (receive a new card), or stand (keep your current cards).\n'
    'Jacks, Queens, and Kings are worth 10.\n'
    'Aces are worth either 1 or 11.\n'
    'The dealer will stop hitting after 17.\n'
    "If your hand is higher than the dealer's, or if the dealer busts, you win!\n"
    'A hand of exactly an ace and a 10 is blackjack, and gives you a triple payout!\n'
    'Payouts are as follows:\n'
    '- Beat dealer: 1:1\n'
    '- Blackjack: 3:1\n'
    '- Five-card 21: 5:1\n'
    '- Triple sevens: 7:1\n')
    start_screen()
  else:
    clear()
    print('Please enter a valid command.\n')
    start_screen()

# SHOP MENU
def shop_menu():
  print('Welcome to the shop!\n'
        'Here, you can buy perks and items using credits you earn in the game.\n'
        "To go back, type 'back'\n"
        'What would you like to buy?\n')
  print('ITEMS\n'
        'All items are single use!\n')
  print("- Transmutator: If you have 21, discard your hand and draw blackjack. 5000 credits. (trans)\n")
  print('PERKS\n'
        'These are permanent and apply to every game you play!\n')
  print("- Jackpot: When you win a hand, you have a small chance of getting a 10x bonus payout. 10,000 credits. (jackpot)\n"
        "- Safety Net: If you lose a hand, you have a small chance of keeping your bet. 7,000 credits. (net)\n")

  buy_ans = input()

  if buy_ans == 'jackpot': #jackpot P
    if bank[0] >= 10000:
      clear()
      print('Are you sure you want to buy the Jackpot perk for 10,000 credits? y/n')
      ans = input()
      if ans == 'y':
        already_owned = False
        for v in bought_perks:
          if v == 'Jackpot':
            already_owned = True
        if already_owned == True:
          clear()
          print('You already own this perk!\n')
          shop_menu()
        else:
          clear()
          print('Successfully bought the Jackpot perk!\n')
          for v in bought_perks:
            if v == 'Nothing':
              bought_perks.remove('Nothing')
          bank[0] -= 10000
          print(f'Your new balance is {bank[0]} \n')
          bought_perks.append('Jackpot')
          if bank[0] < 10: #reset bank if bankrupt
                print("You're bankrupt! Resetting balance to 10 credits.\n")
                bank[0] = 10
          shop_menu()
      elif ans == 'n':
        clear()
        shop_menu()
      else:
        clear()
        print('Invalid command, returning to shop\n')
        shop_menu()
    elif bank[0] < 10000:
      clear()
      print('Insufficient balance!\n')
      shop_menu()

  elif buy_ans == 'net': #net P
    if bank[0] >= 7000:
      clear()
      print('Are you sure you want to buy the Safety Net perk for 7,000 credits? y/n')
      ans = input()
      if ans == 'y':
        already_owned = False
        for v in bought_perks:
          if v == 'Safety Net':
            already_owned = True
        if already_owned == True:
          clear()
          print('You already own this perk!\n')
          shop_menu()
        else:
          clear()
          print('Successfully bought the Safety Net perk!\n')
          for v in bought_perks:
            if v == 'Nothing':
              bought_perks.remove('Nothing')
          bank[0] -= 7000
          print(f'Your new balance is {bank[0]} \n')
          bought_perks.append('Safety Net')
          if bank[0] < 10: #reset bank if bankrupt
                print("You're bankrupt! Resetting balance to 10 credits.\n")
                bank[0] = 10
          shop_menu()
      elif ans == 'n':
        clear()
        shop_menu()
      else:
        clear()
        print('Invalid command, returning to shop\n')
        shop_menu()
    elif bank[0] < 10000:
      clear()
      print('Insufficient balance!\n')
      shop_menu()

  elif buy_ans == 'trans': #trans I
    if bank[0] >= 5000:
      clear()
      print('Are you sure you want to buy a Transmutator for 5,000 credits? y/n')
      ans = input()
      if ans == 'y':
        clear()
        print('Successfully bought a Transmutator!')
        for v in bought_items:
          if v == 'Nothing':
            bought_items.remove('Nothing')
        bank[0] -= 5000
        print(f'Your new balance is {bank[0]} \n')
        bought_items.append('Transmutator')
        if bank[0] < 10: #reset bank if bankrupt
                print("You're bankrupt! Resetting balance to 10 credits.\n")
                bank[0] = 10
        shop_menu()
      elif ans == 'n':
        clear()
        shop_menu()
      else:
        clear()
        print('Invalid command, returning to shop\n')
        shop_menu()
    if bank[0] < 5000:
      clear()
      print('Insufficient balance!\n')
      shop_menu()

  elif buy_ans == 'brag': #Bragging Rights P
    if bank[0] >= 1000000000000: #PRICE
      clear()
      print('Are you sure you want to buy the Bragging Rights perk for 1,000,000,000,000 credits? y/n')
      ans = input()
      if ans == 'y':
        already_owned = False
        for v in bought_perks:
          if v == 'Bragging Rights':
            already_owned = True
        if already_owned == True:
          clear()
          print('You already own this perk!\n')
          shop_menu()
        else:
          clear()
          print('Successfully bought the Bragging Rights perk!\n'
                '(what the hell is wrong with you?)\n')
          bought_perks.remove('Nothing')
          bank[0] -= 1000000000000 #PRICE
          print(f'Your new balance is {bank[0]} \n')
          bought_perks.append('Bragging Rights')
          if bank[0] < 10: #reset bank if bankrupt
                print("You're bankrupt! Resetting balance to 10 credits.\n")
                bank[0] = 10
          shop_menu()
      elif ans == 'n':
        clear()
        shop_menu()
      else:
        clear()
        print('Invalid command, returning to shop\n')
        shop_menu()
    elif bank[0] < 10000:
      clear()
      print('Insufficient balance!\n')
      shop_menu()

  elif buy_ans == '[]': #Template P
    if bank[0] >= 0: #PRICE
      clear()
      print('Are you sure you want to buy the [] perk for [] credits? y/n')
      ans = input()
      if ans == 'y':
        already_owned = False
        for v in bought_perks:
          if v == '[]':
            already_owned = True
        if already_owned == True:
          clear()
          print('You already own this perk!\n')
          shop_menu()
        else:
          clear()
          print('Successfully bought the [] perk!\n')
          bought_perks.remove('Nothing')
          bank[0] -= 0 #PRICE
          print(f'Your new balance is {bank[0]} \n')
          bought_perks.append('[]')
          if bank[0] < 10: #reset bank if bankrupt
                print("You're bankrupt! Resetting balance to 10 credits.\n")
                bank[0] = 10
          shop_menu()
      elif ans == 'n':
        clear()
        shop_menu()
      else:
        clear()
        print('Invalid command, returning to shop\n')
        shop_menu()
    elif bank[0] < 10000:
      clear()
      print('Insufficient balance!\n')
      shop_menu()
 
  elif buy_ans == '[]': #Template I
    if bank[0] >= 0: #PRICE
      clear()
      print('Are you sure you want to buy a [] for [] credits? y/n')
      ans = input()
      if ans == 'y':
        clear()
        print('Successfully bought a []!')
        bought_items.remove('Nothing')
        bank[0] -= 0 #PRICE
        print(f'Your new balance is {bank[0]} \n')
        bought_items.append('[]')
        if bank[0] < 10: #reset bank if bankrupt
                print("You're bankrupt! Resetting balance to 10 credits.\n")
                bank[0] = 10
        shop_menu()
      elif ans == 'n':
        clear()
        shop_menu()
      else:
        clear()
        print('Invalid command, returning to shop\n')
        shop_menu()
    if bank[0] < 0: #PRICE
      clear()
      print('Insufficient balance!\n')
      shop_menu()

  elif buy_ans == 'back':
    clear()
    main_menu()
  else:
    clear()
    print('Invalid command, returning to shop\n')
    shop_menu()

# SAVE MENU
def save_menu():
  print('Are you sure you want to save? (y/n)')
  print('Your current bank, items, and perks will be saved.')
  save_ans = input()
  if save_ans == 'y':
    f = open('data.txt', 'w')
    for v in bank:
      f.write(str(v) + ',')
    for v in bought_items:
      f.write('@@' + str(v) + ',')
    for v in bought_perks:
      f.write('&&' + str(v) + ',')
    f.close()
    clear()
    print('Saved!\n')
    main_menu()
  elif save_ans == 'n':
    clear()
    main_menu()
  else:
    clear()
    print('Please enter a valid command.\n')
    save_menu()

# LOAD MENU
def load_menu():
  print('Would you like to load a previous save? (y/n)')
  load_ans = input()
  if load_ans == 'y':
    file = open('data.txt', 'r')
    lines = file.read().split(',')
    print(lines)

    bank_str = lines[0] #converting bank string into an integer
    def convert(bank_int):
      s = [str(i) for i in bank_int]
      res = int(''.join(s))
      return(res)
    bank_int = [eval(i) for i in bank_str]
    bank_rep = convert(bank_int)
    bank[0] = bank_rep

    for v in lines: #sorting items and perks
      if v.startswith('@@'):
        v1 = re.sub('[@@]', '', v)
        bought_items.append(v1)
      elif v.startswith('&&'):
        v1 = re.sub('[&&]', '', v)
        bought_perks.append(v1)

    print(bank)
    for v in bought_items:
      if v == 'Nothing':
        bought_items.remove('Nothing')
    print(bought_items)
    for v in bought_perks:
      if v == 'Nothing':
        bought_perks.remove('Nothing')
    print(bought_perks)

    clear()
    print('Save loaded!\n')
    main_menu()
  elif load_ans == 'n':
    clear()
    main_menu()
  else:
    clear()
    print('Please enter a valid command.')
    load_menu()

# MAIN MENU
def main_menu():
  print('Please choose an option:')
  print('- Deal a hand (deal)')
  print('- Check your balance (bank)')
  print('- Go to the shop (shop)')
  print('- Check your items and perks (items)\n')
  print('- Save your game (save)')
  print('- Load a previously saved game (load)')
  print('- Shut down (quit)')
  main_ans = input()
  if main_ans == 'deal':
    clear()
    bet_menu()
  elif main_ans == 'bank':
    clear()
    print(f'Your current balance is {bank[0]} \n')
    main_menu()
  elif main_ans == 'shop':
    clear()
    shop_menu()
  elif main_ans == 'items':
    clear()
    print('Your items:', bought_items)
    print('Your perks:', bought_perks, '\n')
    main_menu()
  elif main_ans == 'save':
    clear()
    save_menu()
  elif main_ans == 'load':
    clear()
    load_menu()
  elif main_ans == 'quit':
    clear()
    quit_menu()
  else:
    clear()
    print('Please enter a valid command.\n')
    main_menu()

# BET MENU
def bet_menu():
  print('How much would you like to bet?')
  bet_ans = input()

  integers = True #check for strings to make it idiot proof
  print(list(bet_ans))
  for char in list(bet_ans):
    try:
      int(char)
    except ValueError:
      integers = False
  if integers == False:
    clear()
    print('Only input numbers!\n')
    bet_menu()
  elif integers == True:
    print('Valid input')
    bet_ans = int(bet_ans) #turn input string into integer
    if bet_ans > bank[0]:
      clear()
      print('Insufficient balance!\n')
      bet_menu()
    elif bet_ans < 10:
      clear()
      print('Minimum bet is 10!\n')
      bet_menu()
    elif bet_ans <= bank[0]:
      clear()
      #print('Valid bet')
      bet[0] = bet_ans
      deal_menu()

# DEAL MENU (aka hell)
numbers = ['Ace', 2, 3, 4, 5, 6, 7, 8, 9, 10, 'Jack', 'Queen', 'King']

player_val = []
dealer_val = []

def jackpot_check(): #checks for and applies jackpot perk
  jackpotval = False
  for v in bought_perks:
    if v == 'Jackpot':
      jackpotval = True
  if jackpotval == True:
    chance = random.randint(1,100)
    if chance <= 10: #change to mess with jackpot chance, default = 10
      time.sleep(2)
      print('Wait a second...')
      time.sleep(3)
      print('JACKPOT!!!\n')
      time.sleep(1)
      bank[0] += (bet[0] * 10)

def net_check(): #checks for and applies safety net perk
  netval = False
  for v in bought_perks:
    if v == 'Safety Net':
      netval = True
  if netval == True:
    chance = random.randint(1,100)
    if chance <= 15: #change this to mess with net chance, default = 15
      time.sleep(2)
      print('Luckily...\n')
      time.sleep(2)
      clear()
      print('Your safety net activated!')
      print(f'Your balance is safe at {bank[0]} \n')
      time.sleep(1)
      main_menu()

def deal_menu():
  player_val.clear() #clear hands at start of a deal
  dealer_val.clear()
  random.shuffle(numbers)

  def int_deal():
    for v in numbers:
      if v == 'Ace':
        target_index = numbers.index('Ace')
        numbers[target_index] = 11
      elif v == 'Jack':
        target_index = numbers.index('Jack')
        numbers[target_index] = 10
      elif v == 'Queen':
        target_index = numbers.index('Queen')
        numbers[target_index] = 10
      elif v == 'King':
        target_index = numbers.index('King')
        numbers[target_index] = 10

    pl_rand_num = random.choice(numbers) #random card drawn for player
    dl_rand_num = random.choice(numbers) #random card drawn for dealer

    player_val.append(pl_rand_num) #random card added to player's hand
    dealer_val.append(dl_rand_num) #random card added to dealer's hand
    
  '''#DEBUG SHIT
  player_val = [0, 0, 0]
  player_val[0] = 7
  player_val[1] = 7
  #END OF DEBUG SHIT'''

  int_deal()
  int_deal() #deal 2 cards

  if sum(player_val) == 22: #for double aces
      if len(player_val) == 2:
        player_val[1] = 1

  print('Your hand:', player_val)
  print(f'Value: {sum(player_val)} \n')

  if sum(player_val) == 21: #check for blackjack
    if len(player_val) == 2:
      time.sleep(2)
      print('Blackjack!')
      bank[0] += (bet[0] * 3)
      jackpot_check() #jackpot perk check
      print(f'Your new balance is {bank[0]} \n')
      time.sleep(1)
      main_menu()
  else:
    og_num = dealer_val[1] #assign second number to a variable
    hid_dealer_val = dealer_val #make a new list to hide dealer's second card
    hid_dealer_val[1] = '???'
    print("Dealer's hand:", hid_dealer_val, '\n')

  def pl_deal(): #player deal function (hitting)
    pl_rand_num = random.choice(numbers)
    player_val.append(pl_rand_num)

  def dl_deal(): #dealer hit function (after standing)
    dl_rand_num = random.choice(numbers)
    dealer_val.append(dl_rand_num)

  def stand_func(): #stand function
    dealer_val[1] = og_num #replaces hidden number with the original
    if sum(dealer_val) == 22: #for double aces
      if len(dealer_val) == 2:
        dealer_val[1] = 1
    print("Dealer's hand:", dealer_val)
    print(f'Value: {sum(dealer_val)} \n')
    time.sleep(2)
    
    while sum(dealer_val) < 17:
      time.sleep(1)
      clear()
      print('Dealer draws!\n')
      dl_deal()
      print(dealer_val)
      print(f'Value: {sum(dealer_val)} \n')
      if sum(dealer_val) > 21:
        ace_hand = False
        for v in dealer_val: #check if hand has any aces
          if v == 11:
            ace_hand = True
        if ace_hand == True:
          for v in dealer_val:
            if v == 11: #turn aces into 1s
              target_index = dealer_val.index(11)
              dealer_val[target_index] = 1
              clear()
              print(dealer_val)
              print(f'Value: {sum(dealer_val)} \n')
        elif ace_hand == False: #bust if no aces
          time.sleep(1)
          print('Dealer busts! You win!')
          bank[0] += bet[0]
          jackpot_check() #jackpot perk check
          print(f'Your new balance is {bank[0]} \n')
          time.sleep(1)
          main_menu()
    if sum(dealer_val) >= 17:
      if sum(dealer_val) < sum(player_val): #win
        time.sleep(1)
        print('You win!')
        bank[0] += bet[0]
        jackpot_check() #jackpot perk check
        print(f'Your new balance is {bank[0]} \n')
        time.sleep(1)
        main_menu()
      elif sum(dealer_val) == sum(player_val): #push
        time.sleep(1)
        print('Push\n')
        time.sleep(1)
        main_menu()
      elif sum(dealer_val) > sum(player_val): #lose
        time.sleep(1)
        print('You lose...')
        net_check()
        bank[0] -= bet[0]
        print(f'Your new balance is {bank[0]} \n')
        if bank[0] < 10: #reset bank if bankrupt
                print("You're bankrupt! Resetting balance to 10 credits.\n")
                bank[0] = 10
        time.sleep(1)
        main_menu()

  def deal_options(): #main menu, shown after initial deal, allows player to hit or stand
      print('Please choose an option:')
      print('- Hit (hit)')
      print('- Stand (stand)')
      deal_ans = input()

      if deal_ans == 'hit':
        clear()
        print('Dealing card...\n')
        pl_deal()
        #player_value[2] = 7 #ONLY FOR DEBUGGING
        
        if sum(player_val) > 21: #check for bust
          ace_hand = False
          for v in player_val: #check if hand has any aces
            if v == 11:
              ace_hand = True
          if ace_hand == True:
            for v in player_val:
              if v == 11: #turn aces into 1s
                target_index = player_val.index(11)
                player_val[target_index] = 1
                time.sleep(1)
                print(player_val)
                print(f'Value: {sum(player_val)} \n')
                deal_options()
          elif ace_hand == False: #bust if no aces
            if sum(player_val) > 21:
              time.sleep(1)
              print(player_val)
              print(f'Value: {sum(player_val)} \n')
              time.sleep(2)
              print('Bust...\n')
              net_check()
              bank[0] -= bet[0]
              print(f'Your new balance is {bank[0]} \n')
              if bank[0] < 10: #reset bank if bankrupt
                print("You're bankrupt! Resetting balance to 10 credits.\n")
                bank[0] = 10
              main_menu()

        elif sum(player_val) < 21: #successful hit
          time.sleep(1)
          print(player_val)
          print(f'Value: {sum(player_val)} \n')
          deal_options()
        elif sum(player_val) == 21: #no hitting if hand is at 21
          if len(player_val) == 5:
            time.sleep(1)
            print(player_val)
            print(f'Value: {sum(player_val)} \n')
            print('A five-card 21! Amazing!')
            bank[0] += (bet[0] * 5)
            jackpot_check() #jackpot perk check
            print(f'Your new balance is {bank[0]} \n')
            time.sleep(1)
            main_menu()
          elif len(player_val) == 3:
            all_seven = True
            if all_seven == True:
              for v in (player_val):
                if v != 7:
                  all_seven = False
            if all_seven == True:
              time.sleep(1)
              print(player_val)
              print(f'Value: {sum(player_val)} \n')
              print('Triple sevens! Incredible!')
              bank[0] += (bet[0] * 7)
              jackpot_check() #jackpot perk check
              print(f'Your new balance is {bank[0]} \n')
              time.sleep(1)
              main_menu()
          else:
            time.sleep(1)
            clear()
            print(f'Standing at {sum(player_val)} \n')
            time.sleep(1)
            stand_func()
      elif deal_ans == 'stand': #stand option
        clear()
        print(f'Standing at {sum(player_val)} \n')
        time.sleep(1)
        stand_func()
      else:
        clear()
        print('Please input a valid command.\n')
        print(player_val)
        print(f'Value: {sum(player_val)} \n')
        deal_options()
        
  deal_options() #starts initial main menu after cards are dealt

start_screen() #initial start screen activation