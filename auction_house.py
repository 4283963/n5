import random
from antique import Antique, ANTIQUE_TEMPLATES, RARITY_WEIGHTS


class AuctionHouse:
    def __init__(self):
        self.current_items = []
        self.day = 1
        self.market_sentiment = random.uniform(0.8, 1.2)

    def get_available_templates(self, reputation=0):
        available = []
        for template in ANTIQUE_TEMPLATES:
            rarity = template.get("rarity", "common")
            min_rep = RARITY_WEIGHTS.get(rarity, {}).get("min_reputation", 0)
            if reputation >= min_rep:
                available.append(template)
        return available

    def get_rarity_probabilities(self, reputation=0):
        base_probs = {
            "common": 0.6,
            "rare": 0.3,
            "epic": 0.08,
            "legendary": 0.02,
        }

        if reputation >= 300:
            return {
                "common": 0.35,
                "rare": 0.35,
                "epic": 0.20,
                "legendary": 0.10,
            }
        elif reputation >= 150:
            return {
                "common": 0.45,
                "rare": 0.35,
                "epic": 0.15,
                "legendary": 0.05,
            }
        elif reputation >= 50:
            return {
                "common": 0.55,
                "rare": 0.35,
                "epic": 0.08,
                "legendary": 0.02,
            }
        else:
            return {
                "common": 0.85,
                "rare": 0.15,
                "epic": 0,
                "legendary": 0,
            }

    def select_template_by_rarity(self, reputation=0):
        available_templates = self.get_available_templates(reputation)
        if not available_templates:
            return random.choice(ANTIQUE_TEMPLATES)

        probs = self.get_rarity_probabilities(reputation)

        rarity_templates = {}
        for template in available_templates:
            rarity = template.get("rarity", "common")
            if rarity not in rarity_templates:
                rarity_templates[rarity] = []
            rarity_templates[rarity].append(template)

        rand_val = random.random()
        cumulative = 0
        selected_rarity = "common"

        for rarity in ["common", "rare", "epic", "legendary"]:
            cumulative += probs.get(rarity, 0)
            if rand_val <= cumulative and rarity in rarity_templates:
                selected_rarity = rarity
                break

        if selected_rarity not in rarity_templates or not rarity_templates[selected_rarity]:
            for rarity in ["common", "rare", "epic", "legendary"]:
                if rarity in rarity_templates and rarity_templates[rarity]:
                    selected_rarity = rarity
                    break

        return random.choice(rarity_templates[selected_rarity])

    def generate_items(self, count=5, reputation=0):
        self.current_items = []
        for _ in range(count):
            template = self.select_template_by_rarity(reputation)
            antique = Antique(template=template)
            antique.current_price = int(antique.current_price * self.market_sentiment)
            self.current_items.append(antique)

    def update_prices(self):
        for item in self.current_items:
            change = random.uniform(-0.15, 0.2)
            item.current_price = int(item.current_price * (1 + change))
            if change > 0.05:
                item.price_trend = "上涨"
            elif change < -0.05:
                item.price_trend = "下跌"
            else:
                item.price_trend = "稳定"

    def next_day(self):
        self.day += 1
        self.market_sentiment = random.uniform(0.85, 1.15)
        self.generate_items()

    def get_item(self, index):
        try:
            if not isinstance(index, int):
                return None
            if 0 <= index < len(self.current_items):
                return self.current_items[index]
        except Exception:
            pass
        return None

    def remove_item(self, index):
        try:
            if not isinstance(index, int):
                return None
            if 0 <= index < len(self.current_items):
                return self.current_items.pop(index)
        except Exception:
            pass
        return None

    def show_items(self):
        if not self.current_items:
            return "  (暂无拍卖品)"
        result = []
        for i, item in enumerate(self.current_items):
            trend_symbol = "↑" if item.price_trend == "上涨" else "↓" if item.price_trend == "下跌" else "→"
            result.append(f"  {i+1}. {item} {trend_symbol}")
        return "\n".join(result)

    def show_detailed_items(self):
        if not self.current_items:
            return "  (暂无拍卖品)"
        result = []
        for i, item in enumerate(self.current_items):
            result.append(f"  {i+1}. {item.get_detailed_info()}")
            if item.inspected:
                result.append(f"     放大镜: {item.magnify_inspect()}")
            if item.scratched:
                result.append(f"     刮擦测试: {item.scratch_test()}")
            result.append("")
        return "\n".join(result)

    def get_market_status(self):
        if self.market_sentiment > 1.1:
            return "火爆"
        elif self.market_sentiment < 0.9:
            return "低迷"
        else:
            return "平稳"
