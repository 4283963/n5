from antique import Antique


class Player:
    def __init__(self):
        self.money = 50000
        self.inventory = []
        self.magnify_count = 5
        self.scratch_count = 3
        self.total_earnings = 0
        self.total_spent = 0
        self.deals_won = 0
        self.deals_lost = 0
        self.reputation = 0
        self.reputation_title = "新手"
        self.correct_identifications = 0
        self.wrong_identifications = 0
        self._trade_lock = False

    def update_reputation_title(self):
        if self.reputation >= 300:
            self.reputation_title = "传奇鉴宝师"
        elif self.reputation >= 150:
            self.reputation_title = "鉴宝大师"
        elif self.reputation >= 50:
            self.reputation_title = "资深收藏家"
        elif self.reputation >= 0:
            self.reputation_title = "新手"
        else:
            self.reputation_title = "走眼王"

    def add_reputation(self, amount, antique_rarity="common"):
        rarity_multiplier = {
            "common": 1,
            "rare": 1.5,
            "epic": 2,
            "legendary": 3,
        }
        multiplier = rarity_multiplier.get(antique_rarity, 1)
        actual_gain = int(amount * multiplier)
        self.reputation += actual_gain
        self.update_reputation_title()
        return actual_gain

    def lose_reputation(self, amount, antique_rarity="common"):
        rarity_multiplier = {
            "common": 1,
            "rare": 1.2,
            "epic": 1.5,
            "legendary": 2,
        }
        multiplier = rarity_multiplier.get(antique_rarity, 1)
        actual_loss = int(amount * multiplier)
        self.reputation -= actual_loss
        self.update_reputation_title()
        return actual_loss

    def buy_antique(self, antique: Antique) -> bool:
        if self._trade_lock:
            return False

        self._trade_lock = True
        try:
            if antique is None:
                return False
            if antique.current_price <= 0:
                return False
            if self.money < antique.current_price:
                return False
            if self.money - antique.current_price < 0:
                return False

            original_money = self.money
            self.money -= antique.current_price

            if self.money < 0:
                self.money = original_money
                return False

            self.inventory.append(antique)
            self.total_spent += antique.current_price
            return True
        finally:
            self._trade_lock = False

    def sell_antique(self, index: int):
        if self._trade_lock:
            return None, 0

        self._trade_lock = True
        try:
            if not isinstance(index, int):
                return None, 0
            if index < 0 or index >= len(self.inventory):
                return None, 0

            antique = self.inventory.pop(index)
            sell_price = antique.get_sell_price()
            self.money += sell_price
            self.total_earnings += sell_price
            if antique.is_real:
                self.deals_won += 1
            else:
                self.deals_lost += 1
            return antique, sell_price
        finally:
            self._trade_lock = False

    def use_magnify(self) -> bool:
        if self.magnify_count > 0:
            self.magnify_count -= 1
            return True
        return False

    def use_scratch(self) -> bool:
        if self.scratch_count > 0:
            self.scratch_count -= 1
            return True
        return False

    def get_status(self):
        return {
            "money": self.money,
            "inventory_count": len(self.inventory),
            "magnify_count": self.magnify_count,
            "scratch_count": self.scratch_count,
            "total_earnings": self.total_earnings,
            "total_spent": self.total_spent,
            "deals_won": self.deals_won,
            "deals_lost": self.deals_lost,
            "reputation": self.reputation,
            "reputation_title": self.reputation_title,
            "correct_identifications": self.correct_identifications,
            "wrong_identifications": self.wrong_identifications,
        }

    def show_inventory(self):
        if not self.inventory:
            return "  (空)"
        result = []
        for i, item in enumerate(self.inventory):
            result.append(f"  {i+1}. {item}")
        return "\n".join(result)

    def show_detailed_inventory(self):
        if not self.inventory:
            return "  (空)"
        result = []
        for i, item in enumerate(self.inventory):
            result.append(f"  {i+1}. {item.get_detailed_info()}")
            if item.inspected:
                result.append(f"     放大镜: {item.magnify_inspect()}")
            if item.scratched:
                result.append(f"     刮擦测试: {item.scratch_test()}")
            result.append("")
        return "\n".join(result)
