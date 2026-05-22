import random

ANTIQUE_TEMPLATES = [
    {
        "name": "青花瓷瓶",
        "era": "明代",
        "base_price": 5000,
        "rarity": "common",
        "descriptions": {
            "real": ["釉面温润如玉", "底部有大明宣德年制款识", "花纹线条流畅自然"],
            "fake": ["釉面过于光亮", "款识字体生硬", "花纹略显呆板"]
        }
    },
    {
        "name": "翡翠扳指",
        "era": "清代",
        "base_price": 8000,
        "rarity": "common",
        "descriptions": {
            "real": ["色泽翠绿均匀", "内部有天然棉絮", "手感温润"],
            "fake": ["颜色过于鲜艳", "内部无自然纹理", "手感冰凉"]
        }
    },
    {
        "name": "青铜鼎",
        "era": "商周",
        "base_price": 15000,
        "rarity": "rare",
        "descriptions": {
            "real": ["有自然铜锈", "铭文古朴有力", "器形规整"],
            "fake": ["铜锈浮于表面", "铭文模糊不清", "器形略有偏差"]
        }
    },
    {
        "name": "古玉璧",
        "era": "汉代",
        "base_price": 12000,
        "rarity": "common",
        "descriptions": {
            "real": ["玉质温润", "有自然沁色", "工艺精湛"],
            "fake": ["玉质干涩", "沁色不自然", "工艺粗糙"]
        }
    },
    {
        "name": "唐三彩马",
        "era": "唐代",
        "base_price": 20000,
        "rarity": "rare",
        "descriptions": {
            "real": ["釉色斑斓", "造型生动", "有开片纹路"],
            "fake": ["釉色单调", "造型僵硬", "无自然开片"]
        }
    },
    {
        "name": "宋瓷茶盏",
        "era": "宋代",
        "base_price": 18000,
        "rarity": "rare",
        "descriptions": {
            "real": ["胎质细腻", "釉色天青", "开片自然"],
            "fake": ["胎质粗糙", "釉色不均", "开片不自然"]
        }
    },
    {
        "name": "名人字画",
        "era": "明清",
        "base_price": 25000,
        "rarity": "rare",
        "descriptions": {
            "real": ["墨迹自然", "印章清晰", "笔法流畅"],
            "fake": ["墨迹浮于纸上", "印章模糊", "笔法生硬"]
        }
    },
    {
        "name": "紫檀木盒",
        "era": "清代",
        "base_price": 6000,
        "rarity": "common",
        "descriptions": {
            "real": ["木纹理清晰", "包浆自然", "做工精细"],
            "fake": ["木纹不自然", "包浆肤浅", "做工粗糙"]
        }
    },
    {
        "name": "银制酒壶",
        "era": "元代",
        "base_price": 9000,
        "rarity": "common",
        "descriptions": {
            "real": ["有自然氧化层", "纹饰精美", "分量十足"],
            "fake": ["氧化层不自然", "纹饰简单", "分量较轻"]
        }
    },
    {
        "name": "金丝楠木家具",
        "era": "明代",
        "base_price": 35000,
        "rarity": "epic",
        "descriptions": {
            "real": ["木质纹理如金丝", "有淡淡香气", "榫卯精密"],
            "fake": ["木纹不明显", "有刺鼻气味", "结构松散"]
        }
    },
    {
        "name": "古钱币",
        "era": "春秋战国",
        "base_price": 3000,
        "rarity": "common",
        "descriptions": {
            "real": ["包浆自然", "文字清晰", "边缘磨损自然"],
            "fake": ["包浆不自然", "文字模糊", "边缘过于整齐"]
        }
    },
    {
        "name": "象牙雕刻",
        "era": "清代",
        "base_price": 15000,
        "rarity": "rare",
        "descriptions": {
            "real": ["纹理清晰", "雕工精细", "包浆自然"],
            "fake": ["纹理不自然", "雕工粗糙", "包浆肤浅"]
        }
    },
    {
        "name": "商代甲骨文",
        "era": "商代",
        "base_price": 50000,
        "rarity": "epic",
        "descriptions": {
            "real": ["甲骨有自然裂纹", "文字刀法有力", "有占卜灼烧痕迹"],
            "fake": ["裂纹过于规整", "文字软弱无力", "灼烧痕迹不自然"]
        }
    },
    {
        "name": "汝窑天青釉瓶",
        "era": "宋代",
        "base_price": 80000,
        "rarity": "legendary",
        "descriptions": {
            "real": ["釉色如雨过天青", "开片细密如蝉翼", "底有芝麻钉"],
            "fake": ["釉色过于刺眼", "开片不自然", "底足工艺粗糙"]
        }
    },
    {
        "name": "乾隆玉玺",
        "era": "清代",
        "base_price": 100000,
        "rarity": "legendary",
        "descriptions": {
            "real": ["玉质温润如羊脂", "印文篆刻工整", "有皇家使用痕迹"],
            "fake": ["玉质干涩", "印文呆板", "痕迹人为伪造"]
        }
    },
    {
        "name": "敦煌壁画残卷",
        "era": "唐代",
        "base_price": 60000,
        "rarity": "epic",
        "descriptions": {
            "real": ["颜料历经千年不褪", "线条有唐代风格", "纸张有岁月痕迹"],
            "fake": ["颜料过于鲜艳", "线条模仿痕迹重", "纸张做旧明显"]
        }
    },
    {
        "name": "元青花鬼谷子下山",
        "era": "元代",
        "base_price": 150000,
        "rarity": "legendary",
        "descriptions": {
            "real": ["青花发色浓艳", "人物绘画栩栩如生", "胎底有火石红"],
            "fake": ["青花发色灰暗", "人物造型僵硬", "胎底无自然老化"]
        }
    },
]

RARITY_WEIGHTS = {
    "common": {"min_reputation": 0, "display_name": "普通"},
    "rare": {"min_reputation": 50, "display_name": "稀有"},
    "epic": {"min_reputation": 150, "display_name": "史诗"},
    "legendary": {"min_reputation": 300, "display_name": "传说"},
}


class Antique:
    def __init__(self, template=None, is_real=None):
        if template is None:
            template = random.choice(ANTIQUE_TEMPLATES)

        self.template = template
        self.name = template["name"]
        self.era = template["era"]
        self.base_price = template["base_price"]
        self.rarity = template.get("rarity", "common")

        if is_real is None:
            real_rate = self._get_real_rate_by_rarity()
            self.is_real = random.random() < real_rate
        else:
            self.is_real = is_real

        self.current_price = self._generate_price()
        self.price_trend = random.choice(["上涨", "下跌", "稳定"])
        self.inspected = False
        self.scratched = False
        self.appraisal_result = None

    def _get_real_rate_by_rarity(self):
        rates = {
            "common": 0.45,
            "rare": 0.35,
            "epic": 0.25,
            "legendary": 0.15,
        }
        return rates.get(self.rarity, 0.45)

    def get_rarity_display(self):
        return RARITY_WEIGHTS.get(self.rarity, {}).get("display_name", "普通")

    def get_rarity_color(self):
        colors = {
            "common": "",
            "rare": "★",
            "epic": "★★",
            "legendary": "★★★",
        }
        return colors.get(self.rarity, "")

    def _generate_price(self):
        if self.is_real:
            variance = random.uniform(0.7, 1.3)
        else:
            variance = random.uniform(0.4, 1.0)
        return int(self.base_price * variance)

    def magnify_inspect(self):
        self.inspected = True
        if self.is_real:
            return random.choice(self.template["descriptions"]["real"])
        else:
            return random.choice(self.template["descriptions"]["fake"])

    def scratch_test(self):
        self.scratched = True
        if self.is_real:
            real_indices = [i for i, desc in enumerate(self.template["descriptions"]["real"])]
            idx = random.choice(real_indices)
            return self.template["descriptions"]["real"][idx]
        else:
            fake_indices = [i for i, desc in enumerate(self.template["descriptions"]["fake"])]
            idx = random.choice(fake_indices)
            return self.template["descriptions"]["fake"][idx]

    def get_appraisal(self):
        if self.inspected and self.scratched:
            if random.random() < 0.85:
                self.appraisal_result = self.is_real
                return "真品" if self.is_real else "赝品"
            else:
                self.appraisal_result = not self.is_real
                return "赝品" if self.is_real else "真品"
        return "鉴定次数不足"

    def get_sell_price(self):
        if self.is_real:
            variance = random.uniform(0.8, 1.5)
        else:
            variance = random.uniform(0.05, 0.3)
        return int(self.base_price * variance)

    def __str__(self):
        rarity_star = self.get_rarity_color()
        if rarity_star:
            return f"[{self.era}] {rarity_star} {self.name} - 估价: ¥{self.current_price:,}"
        return f"[{self.era}] {self.name} - 估价: ¥{self.current_price:,}"

    def get_detailed_info(self):
        info = [
            f"名称: {self.name}",
            f"年代: {self.era}",
            f"稀有度: {self.get_rarity_display()} {self.get_rarity_color()}",
            f"当前价格: ¥{self.current_price:,}",
            f"价格趋势: {self.price_trend}",
        ]
        if self.inspected:
            info.append(f"放大镜观察: {self.magnify_inspect() if hasattr(self, '_last_magnify') else '已观察'}")
        if self.scratched:
            info.append("刮擦测试: 已进行")
        return "\n".join(info)
