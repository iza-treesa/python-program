class VISACard:
    def __init__(self, holder_name, card_number):
        self.holder_name = holder_name
        self.card_number = card_number

    def display_details(self):
        print(self.holder_name)
        print(self.card_number)

    def compute_reward_points(self, purchase_type, amount):
        return amount * 0.01


class HPVISACard(VISACard):
    def compute_reward_points(self, purchase_type, amount):
        points = super().compute_reward_points(purchase_type, amount)
        if purchase_type == "Fuel":
            points += 10
        return points 
# Input
card_type = input()
holder_name = input()
card_number = input()
amount = float(input())
purchase_type = input()

# Processing
if card_type == "VISA":
    card = VISACard(holder_name, card_number)
    card.display_details()
    print(f"{card.compute_reward_points(purchase_type, amount):.2f}")

elif card_type == "HPVISA":
    card = HPVISACard(holder_name, card_number)
    card.display_details()
    print(f"{card.compute_reward_points(purchase_type, amount):.2f}")

else:
    print("InvalidChoice")