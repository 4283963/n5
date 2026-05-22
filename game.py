import random
from player import Player
from auction_house import AuctionHouse
from utils import print_header, print_separator, get_input, get_number_input, pause, print_money, clear_screen


class Game:
    def __init__(self):
        self.player = Player()
        self.auction_house = AuctionHouse()
        self.game_over = False
        self.max_days = 30
        self.auction_house.generate_items(reputation=self.player.reputation)

    def show_status(self):
        status = self.player.get_status()
        print(f"  第 {self.auction_house.day} 天 / 共 {self.max_days} 天")
        print(f"  市场行情: {self.auction_house.get_market_status()}")
        print_separator()
        print(f"  资金: {print_money(status['money'])}")
        print(f"  声望: {status['reputation']} [{status['reputation_title']}]")
        print(f"  库存: {status['inventory_count']} 件")
        print(f"  放大镜: {status['magnify_count']} 次")
        print(f"  刮擦测试: {status['scratch_count']} 次")
        print_separator()

    def get_reputation_unlock_info(self):
        rep = self.player.reputation
        info = []
        if rep < 50:
            info.append(f"  下一称号: 资深收藏家 (还需 {50 - rep} 声望)")
        elif rep < 150:
            info.append(f"  下一称号: 鉴宝大师 (还需 {150 - rep} 声望)")
        elif rep < 300:
            info.append(f"  下一称号: 传奇鉴宝师 (还需 {300 - rep} 声望)")
        else:
            info.append("  已达最高称号!")
        return "\n".join(info)

    def main_menu(self):
        while not self.game_over:
            try:
                print_header("古董拍卖与鉴定模拟")
                self.show_status()
                print("  请选择:")
                print("  1. 进入拍卖行")
                print("  2. 查看库存")
                print("  3. 卖出古董")
                print("  4. 进入下一天")
                print("  5. 查看统计")
                print("  6. 结束游戏")
                print_separator()

                choice = get_input("输入你的选择: ", ["1", "2", "3", "4", "5", "6"])

                if choice == "1":
                    self.auction_menu()
                elif choice == "2":
                    self.show_inventory()
                elif choice == "3":
                    self.sell_menu()
                elif choice == "4":
                    self.next_day()
                elif choice == "5":
                    self.show_stats()
                elif choice == "6":
                    self.confirm_quit()
            except IndexError as e:
                print(f"\n  发生错误: 无效的索引 - {e}")
                print("  请输入正确的编号！")
                pause()
            except ValueError as e:
                print(f"\n  发生错误: 无效的值 - {e}")
                print("  请输入正确的数值！")
                pause()
            except Exception as e:
                print(f"\n  发生错误: {e}")
                print("  游戏将继续运行...")
                pause()

    def auction_menu(self):
        while True:
            print_header("拍卖行")
            self.show_status()
            print("  当前拍卖品:")
            print(self.auction_house.show_items())
            print_separator()
            print("  请选择:")
            print("  1-5. 选择古董进行操作")
            print("  0. 返回主菜单")
            print_separator()

            choice = get_number_input("输入你的选择: ", 0, len(self.auction_house.current_items))

            if choice == 0:
                break
            else:
                self.antique_detail(choice - 1)

    def antique_detail(self, index):
        item = self.auction_house.get_item(index)
        if not item:
            return

        while True:
            print_header(f"古董详情 - {item.name}")
            self.show_status()
            print(f"  {item.get_detailed_info()}")
            print_separator()
            print("  请选择:")
            print("  1. 使用放大镜查看")
            print("  2. 进行刮擦测试")
            print("  3. 购买此古董")
            print("  0. 返回拍卖行")
            print_separator()

            choice = get_input("输入你的选择: ", ["0", "1", "2", "3"])

            if choice == "0":
                break
            elif choice == "1":
                self.use_magnify(item)
            elif choice == "2":
                self.use_scratch(item)
            elif choice == "3":
                if self.buy_antique(index):
                    break

    def use_magnify(self, item):
        if item.inspected:
            print("  这个古董已经用放大镜查看过了！")
            pause()
            return

        if self.player.use_magnify():
            result = item.magnify_inspect()
            print(f"\n  你用放大镜仔细观察...")
            print(f"  观察结果: {result}")
            item._last_magnify = result
        else:
            print("  放大镜次数不足！")
        pause()

    def use_scratch(self, item):
        if item.scratched:
            print("  这个古董已经进行过刮擦测试了！")
            pause()
            return

        if self.player.use_scratch():
            result = item.scratch_test()
            print(f"\n  你小心地进行刮擦测试...")
            print(f"  测试结果: {result}")
        else:
            print("  刮擦测试次数不足！")
        pause()

    def buy_antique(self, index):
        if not isinstance(index, int):
            print("  无效的编号！")
            pause()
            return False

        if index < 0 or index >= len(self.auction_house.current_items):
            print("  无效的编号！")
            pause()
            return False

        try:
            item = self.auction_house.get_item(index)
        except IndexError:
            print("  无效的编号！")
            pause()
            return False

        if not item:
            print("  物品不存在！")
            pause()
            return False

        if self.player.money < item.current_price:
            print(f"  资金不足！需要 {print_money(item.current_price)}，当前 {print_money(self.player.money)}")
            pause()
            return False

        confirm = get_input(f"确定购买 {item.name} 花费 {print_money(item.current_price)}？(y/n): ", ["y", "n"])
        if confirm == "y":
            if self.player.buy_antique(item):
                self.auction_house.remove_item(index)
                print(f"  购买成功！你获得了 {item.name}")
                print(f"  剩余资金: {print_money(self.player.money)}")
                pause()
                return True
            else:
                print("  购买失败！资金可能不足。")
                pause()
                return False
        return False

    def show_inventory(self):
        print_header("我的库存")
        self.show_status()
        print("  库存物品:")
        print(self.player.show_detailed_inventory())
        print_separator()
        pause()

    def sell_menu(self):
        while True:
            print_header("卖出古董")
            self.show_status()
            print("  可出售物品:")
            print(self.player.show_inventory())
            print_separator()

            if not self.player.inventory:
                pause()
                break

            print("  请选择:")
            print(f"  1-{len(self.player.inventory)}. 选择古董出售")
            print("  0. 返回主菜单")
            print_separator()

            choice = get_number_input("输入你的选择: ", 0, len(self.player.inventory))

            if choice == 0:
                break
            else:
                self.sell_antique(choice - 1)

    def sell_antique(self, index):
        if not isinstance(index, int):
            print("  无效的编号！")
            pause()
            return

        if index < 0 or index >= len(self.player.inventory):
            print("  无效的编号！")
            pause()
            return

        try:
            item = self.player.inventory[index]
        except IndexError:
            print("  无效的编号！")
            pause()
            return

        estimated = item.get_sell_price()

        print(f"\n  物品: {item.name} ({item.era})")
        print(f"  稀有度: {item.get_rarity_display()} {item.get_rarity_color()}")
        print(f"  买入价: {print_money(item.current_price)}")
        print(f"  预估卖出价: {print_money(estimated)}")

        confirm = get_input("确定出售？(y/n): ", ["y", "n"])
        if confirm == "y":
            sold_item, sell_price = self.player.sell_antique(index)
            if sold_item:
                print(f"\n  出售成功！")
                print(f"  卖出价: {print_money(sell_price)}")
                if sold_item.is_real:
                    profit = sell_price - sold_item.current_price
                    print(f"  这是真品！你赚了 {print_money(profit)}")
                    rep_gain = self.player.add_reputation(10, sold_item.rarity)
                    self.player.correct_identifications += 1
                    print(f"  声望 +{rep_gain}！")
                    if profit > sold_item.current_price * 0.5:
                        bonus_gain = self.player.add_reputation(5, sold_item.rarity)
                        print(f"  高额收益额外声望 +{bonus_gain}！")
                else:
                    loss = sold_item.current_price - sell_price
                    print(f"  这是赝品！你亏了 {print_money(loss)}")
                    rep_loss = self.player.lose_reputation(8, sold_item.rarity)
                    self.player.wrong_identifications += 1
                    print(f"  声望 -{rep_loss}...")
            else:
                print("  出售失败！")
            pause()

    def next_day(self):
        self.auction_house.day += 1
        self.auction_house.market_sentiment = random.uniform(0.85, 1.15)
        self.auction_house.generate_items(reputation=self.player.reputation)
        self.player.magnify_count = min(5, self.player.magnify_count + 2)
        self.player.scratch_count = min(3, self.player.scratch_count + 1)

        print(f"\n  新的一天开始了！")
        print(f"  市场行情: {self.auction_house.get_market_status()}")
        print(f"  鉴定工具已补充！")
        print(self.get_reputation_unlock_info())

        if self.auction_house.day > self.max_days:
            self.game_over = True
            print(f"\n  游戏结束！{self.max_days} 天已到。")
            pause()
            self.show_final_stats()
        else:
            pause()

    def show_stats(self):
        print_header("游戏统计")
        status = self.player.get_status()
        print(f"  游戏天数: {self.auction_house.day} / {self.max_days}")
        print(f"  当前资金: {print_money(status['money'])}")
        print(f"  声望: {status['reputation']} [{status['reputation_title']}]")
        print(f"  正确鉴定: {status['correct_identifications']} 次")
        print(f"  走眼鉴定: {status['wrong_identifications']} 次")
        print(f"  总收入: {print_money(status['total_earnings'])}")
        print(f"  总支出: {print_money(status['total_spent'])}")
        print(f"  净利润: {print_money(status['total_earnings'] - status['total_spent'])}")
        print(f"  成功交易: {status['deals_won']} 次")
        print(f"  失败交易: {status['deals_lost']} 次")
        print(self.get_reputation_unlock_info())
        print_separator()
        pause()

    def show_final_stats(self):
        print_header("游戏结束 - 最终统计")
        status = self.player.get_status()
        final_money = status['money']

        for item in self.player.inventory:
            final_money += item.get_sell_price()

        profit = final_money - 50000
        print(f"  最终资金: {print_money(final_money)}")
        print(f"  初始资金: {print_money(50000)}")
        print(f"  总利润: {print_money(profit)}")
        print(f"  最终声望: {status['reputation']} [{status['reputation_title']}]")
        print(f"  正确鉴定: {status['correct_identifications']} 次")
        print(f"  走眼鉴定: {status['wrong_identifications']} 次")
        print(f"  成功交易: {status['deals_won']} 次")
        print(f"  失败交易: {status['deals_lost']} 次")
        print_separator()

        if profit > 100000 and status['reputation'] >= 300:
            print("  评级: 传奇鉴宝大师！财富与声望双丰收！")
        elif profit > 50000 and status['reputation'] >= 150:
            print("  评级: 鉴宝名家！眼光独到，声名远扬！")
        elif profit > 10000:
            print("  评级: 初级玩家！继续努力！")
        elif profit > 0:
            print("  评级: 新手入门！勉强保本！")
        else:
            print("  评级: 菜鸟！需要好好学习！")
        print_separator()
        pause()

    def confirm_quit(self):
        confirm = get_input("确定要结束游戏吗？(y/n): ", ["y", "n"])
        if confirm == "y":
            self.game_over = True
            self.show_final_stats()
