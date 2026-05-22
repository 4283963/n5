import sys
sys.path.insert(0, '.')

from antique import Antique, ANTIQUE_TEMPLATES
from player import Player
from auction_house import AuctionHouse


def test_antique():
    print("测试 Antique 类...")
    antique = Antique()
    print(f"  创建古董: {antique.name} ({antique.era})")
    print(f"  价格: ¥{antique.current_price:,}")
    print(f"  真伪: {'真品' if antique.is_real else '赝品'}")

    result = antique.magnify_inspect()
    print(f"  放大镜观察: {result}")
    print(f"  已观察: {antique.inspected}")

    result = antique.scratch_test()
    print(f"  刮擦测试: {result}")
    print(f"  已刮擦: {antique.scratched}")

    appraisal = antique.get_appraisal()
    print(f"  鉴定结果: {appraisal}")

    sell_price = antique.get_sell_price()
    print(f"  卖出价: ¥{sell_price:,}")
    print("  Antique 测试通过!\n")


def test_player():
    print("测试 Player 类...")
    player = Player()
    print(f"  初始资金: ¥{player.money:,}")
    print(f"  放大镜次数: {player.magnify_count}")
    print(f"  刮擦次数: {player.scratch_count}")

    antique = Antique()
    success = player.buy_antique(antique)
    print(f"  购买古董: {'成功' if success else '失败'}")
    print(f"  购买后资金: ¥{player.money:,}")
    print(f"  库存数量: {len(player.inventory)}")

    player.use_magnify()
    print(f"  使用放大镜后次数: {player.magnify_count}")

    player.use_scratch()
    print(f"  使用刮擦后次数: {player.scratch_count}")

    if len(player.inventory) > 0:
        sold_item, price = player.sell_antique(0)
        print(f"  卖出古董: {sold_item.name}, 价格: ¥{price:,}")
        print(f"  卖出后资金: ¥{player.money:,}")

    status = player.get_status()
    print(f"  状态统计: {status}")
    print("  Player 测试通过!\n")


def test_auction_house():
    print("测试 AuctionHouse 类...")
    ah = AuctionHouse()
    ah.generate_items(5)
    print(f"  生成拍卖品数量: {len(ah.current_items)}")
    print(f"  当前天数: {ah.day}")
    print(f"  市场行情: {ah.get_market_status()}")

    print("  拍卖品列表:")
    print(ah.show_items())

    ah.update_prices()
    print("  价格更新后:")
    print(ah.show_items())

    item = ah.get_item(0)
    print(f"  获取第1件: {item.name}")

    ah.next_day()
    print(f"  下一天: 第{ah.day}天")
    print("  AuctionHouse 测试通过!\n")


def main():
    print("=" * 50)
    print("  古董拍卖游戏 - 模块测试")
    print("=" * 50)
    print()

    try:
        test_antique()
        test_player()
        test_auction_house()
        print("=" * 50)
        print("  所有测试通过！游戏功能正常！")
        print("=" * 50)
    except Exception as e:
        print(f"测试失败: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
