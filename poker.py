import random #choice, shuffle
card_values = [2, 3, 4, 5, 6, 7, 8, 9, 10, "J", "Q", "K", "A"]
card_suits = ["Diamonds", "Hearts", "Spades", "Clubs"]
hands = {1: "straight flush",  2: "four of a kind",
         3: "full house", 4: "flush",
         5: "straight", 6: "three of a kind",
         7: "two pair", 8: "one pair", 9: "high card"}
pos_actions = ["raise", "call"]
folded_players = []
wins = 0
total_games = 0

def show_results(no_games: int, wins: int) -> str:
  """Show the game stats from the player's games"""
  if total_games == 0:
      print("No games have been played")
  else:
      print(f"Total number of wins: {wins}")
      print(f"Total games played: {total_games}")
      print(f"Win percentage: {round(100 * wins/total_games, 2)}%")

def generate_cards() -> list[tuple]:
  """Generates a deck of shuffled cards"""
  card_deck = set()
  for suit in card_suits:
      for value in card_values:
          card_deck.add((suit, value))
  return list(card_deck)

def reset_game() -> tuple:
    """Resets the pot, deck, players' cards and money"""
    players = [{"player1": {"money": 100, "cards": []}}, {"player2": {"money": 100, "cards": []}}, {"player3": {"money": 100, "cards": []}},
                   {"user": {"money": 100, "cards": []}}]
    random.shuffle(players)
    return players, 0, []
  

def draw_card(deck: list[tuple],full_deck: list[tuple]) -> list[tuple]:
  """Adds a card to the board/ a player's individual cards"""
  card = random.choice(full_deck)
  deck.append(card)
  full_deck.remove(card)
  return deck, full_deck

def call_bet(player: dict[dict], pot: int,bet: int) -> tuple:
  """Player matches the last bet given in the game"""
  if bet > player['money']:
    player['money'] = 0
  else:
    player['money'] -= bet
  pot += bet
  return player, pot


def raise_bet(player: dict[dict], pot: int, bet: int,user=False) -> tuple:
  """Player raises the last bet given in the game """
  player, pot = call_bet(player, bet, pot)
  if user:
    increase = int(input('How much would you like to raise by?'))
    if increase > player['money']:
      increase = player['money']
  else:
    increase = 10
  bet += increase
  pot += increase
  player['money'] -= increase
  return player, pot, bet

def order_cards(hand: list[tuple], card_mag_val: dict)-> list[tuple]:
  """Orders the player's cards based on value"""
  hand += board
  hand.sort(key=lambda card: card_mag_val[card[1]])
  return hand

def check_flush(hand: list[tuple]) -> bool:
  """Check to see if the hand contains a flush"""
  for i in range(len(card_suits)):
    flush = []
    for j in range(len(hand)):
        if hand[j][0] == card_suits[i]:
            flush.append(hand[j])
        if len(flush) == 5:
            return flush
  return False

def straight(hand: list[tuple], card_val: dict) -> bool:
    """Checks to see if a hand, ordered from 2 to A,
    will result in a straight"""
    cons_count = 1
    for l in range(len(hand)-1):
        m = l + 1
        if card_val[hand[l][1]] == card_val[hand[m][1]] - 1:
            cons_count += 1
        elif card_val[hand[l][1]] == card_val[hand[m][1]]:
            continue
        else:
            cons_count = 1
        if cons_count == 5:
            return True
    return False

def check_pairs(cards: list, matches: int) -> bool:
    """Check a player's hand to see if they are holding
    a type of pair. Used for 4 of a kind, 3 of a kind a"""   
    for playing_card in cards:
        if cards.count(playing_card) == matches:
          return True
    return False

def check_multipairs(cards: list, num_matches: int) -> bool:
    """Check a player's hand to see if they are holding
    multiple types of pairs"""   
    multi_pairs = [cards.count(i) > 1 for i in playing_cards]
    if sum(multi_pairs) == num_matches:
      return True
    return False
  

while True:
    game = input("Do you want to play(yes/no)? ")
    if game.strip().lower() == "no":
      show_results(total_games,wins)
      break
    elif game.strip().lower() == "yes":
        total_games += 1
        card_deck = generate_cards()
        players, pot, board = reset_game()
        while len(board) < 2:
            board, card_deck = draw_card(board,card_deck)
        print("Board:", board)

        for person in players:
            for name, player in person.items():
                draw_card(player['cards'],card_deck)
                draw_card(player['cards'],card_deck)

        last_bet = 0
        while len(board) < 5:
            for person in players:
                if person in folded_players:
                    continue
                print(f"last bet: {last_bet}")
                for name, player in person.items():
                    if player["money"] <= 0:
                        continue
                    print("Pot:", pot)
                    if pot == 0:
                        player["money"] -= 5
                        pot += 5
                        last_bet = 5
                        continue
                    elif name != "user":
                        action = random.choice(pos_actions)
                        if action == "raise":
                           player, pot, last_bet = raise_bet(player,pot,last_bet)
                        elif action == "call":
                            player, pot = call_bet(player, last_bet, pot)

                    elif name == "user":
                        print("Pot:", pot)
                        print(f"User's Money: {player["money"]}")
                        user_action = input(
                            "Do you want to (see cards),(raise), (call) or (fold)? ")
                        while user_action not in ['raise', 'call', 'fold']:
                          if user_action == 'see cards':
                            print("My cards", player["cards"])
                          user_action = input(
                                "Do you want to (see cards),(raise), (call) or (fold)? ")                    
                        if user_action == "raise":
                           player, pot, last_bet = raise_bet(player, pot, last_bet,True)
                        elif user_action == "call":
                            player, pot = call_bet(player, pot, last_bet)
                        elif user_action == "fold":
                            folded_players.append(person)
                            players.remove(person)
                            print(f"{name} folded")

            board, card_deck = draw_card(board, card_deck)
            print("Board:", board)

        card_mag_val = {}
        for magnitude, value in enumerate(card_values, 2):
            card_mag_val[value] = magnitude

        result = {}
        highest_card = 0
        high_cards = {}
        for people in players:
            for person, player in people.items():

                diff_hands = order_cards(player['cards'],card_mag_val)
                suits, playing_cards = zip(*diff_hands)
                playing_cards = list(playing_cards)
                print(f"{person}: {diff_hands}")

                if check_flush(diff_hands):
                  flush = check_flush(diff_hands)
                  
                  # Straight Flush
                  if straight(flush, card_mag_val):
                      result[person] = 1
                  # Flush
                  elif result.get(person) == None or result[person] > 4:
                      result[person] = 4
                
                # 4 of a kind
                if check_pairs(playing_cards,4):
                  result[person] = 2

                # Full House
                if result.get(person) == None or result[person] > 3:
                  if check_multipairs(playing_cards,5):
                    result[person] = 3

                # Straight
                if result.get(person) == None or result[person] > 5:
                  if straight(diff_hands, card_mag_val):
                    result[person] = 5

                # 3 of a kind
                if result.get(person) == None or result.get(person) > 6:
                  if check_pairs(playing_cards,3):
                    result[person] = 6

                # 2 pair
                if result.get(person) == None or result[person] > 7:
                  if check_multipairs(playing_cards,4):
                    result[person] = 7

                # 1 pair
                if result.get(person) == None or result.get(person) > 8:
                  if check_pairs(playing_cards,2):
                    result[person] = 8

                high_card = playing_cards[-1]
                if card_mag_val[high_card] >= highest_card:
                    highest_card = card_mag_val[high_card]
                    high_cards[person] = highest_card
        
        if result.get(name) == None:
          highest_cards = sorted(high_cards.values())
          for name in high_cards:
            if high_cards[name] == highest_cards[0]:
                    result[name] = 9

        results = sorted(result.values())
        winners = []
        for person in result:
            if result[person] == results[0]:
                winners.append(person)
        if "user" in winners:
            wins += 1

        print(f"Pot: {pot}")
        for names in winners:
            print(
                f"Congratulations {names}, you won with a {hands[result[names]]}!! Your prize is £{round(pot / len(winners), 2)}")
