import random

# Настройки колоды
suits = ('♥️', '♦️', '♣️', '♠️')
ranks = ('2', '3', '4', '5', '6', '7', '8', '9', '10', 'Валет', 'Дама', 'Король', 'Туз')
values = {'2': 2, '3': 3, '4': 4, '5': 5, '6': 6, '7': 7, '8': 8, '9': 9, '10': 10,
          'Валет': 10, 'Дама': 10, 'Король': 10, 'Туз': 11}

class Card:
    def __init__(self, suit, rank):
        self.suit = suit
        self.rank = rank
    def __str__(self):
        return f"{self.rank} {self.suit}"

class Deck:
    def __init__(self):
        self.deck = [Card(s, r) for s in suits for r in ranks]
        random.shuffle(self.deck)
    def deal(self):
        return self.deck.pop()

class Hand:
    def __init__(self):
        self.cards = []
        self.value = 0
        self.aces = 0
    def add_card(self, card):
        self.cards.append(card)
        self.value += values[card.rank]
        if card.rank == 'Туз':
            self.aces += 1
    def adjust_for_ace(self):
        while self.value > 21 and self.aces:
            self.value -= 10
            self.aces -= 1

def show_some(player, dealer):
    print("\n--- Рука Дилера ---")
    print(" <карта скрыта>")
    print(f" {dealer.cards[1]}")
    print("\n--- Ваша Рука ---", *player.cards, sep='\n ')
    print(f"Счет: {player.value}")

def show_all(player, dealer):
    print("\n--- Рука Дилера ---", *dealer.cards, sep='\n ')
    print(f"Счет Дилера: {dealer.value}")
    print("\n--- Ваша Рука ---", *player.cards, sep='\n ')
    print(f"Ваш Счет: {player.value}")

# Игровой цикл
while True:
    print("Добро пожаловать в Блэкджек!")
    deck = Deck()

    player_hand = Hand()
    player_hand.add_card(deck.deal())
    player_hand.add_card(deck.deal())

    dealer_hand = Hand()
    dealer_hand.add_card(deck.deal())
    dealer_hand.add_card(deck.deal())

    show_some(player_hand, dealer_hand)

    playing = True
    while playing:
        choice = input("\nХотите взять карту (h) или остановиться (s)? ").lower()

        if choice == 'h':
            player_hand.add_card(deck.deal())
            player_hand.adjust_for_ace()
            show_some(player_hand, dealer_hand)
            if player_hand.value > 21:
                print("\nПЕРЕБОР! Вы проиграли.")
                playing = False
        elif choice == 's':
            playing = False
        else:
            print("Пожалуйста, введите 'h' или 's'.")

    if player_hand.value <= 21:
        while dealer_hand.value < 17:
            dealer_hand.add_card(deck.deal())
            dealer_hand.adjust_for_ace()

        show_all(player_hand, dealer_hand)

        if dealer_hand.value > 21:
            print("\nУ Дилера перебор! ВЫ ВЫИГРАЛИ! 🎉")
        elif dealer_hand.value > player_hand.value:
            print("\nДилер выиграл.")
        elif dealer_hand.value < player_hand.value:
            print("\nВЫ ВЫИГРАЛИ! 🎉")
        else:
            print("\nНичья (Push)!")

    if input("\nХотите сыграть еще раз? (y/n): ").lower() != 'y':
        break