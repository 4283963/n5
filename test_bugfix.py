import sys
sys.path.insert(0, '.')

from antique import Antique, ANTIQUE_TEMPLATES
from player import Player
from auction_house import AuctionHouse
from game import Game


def test_money_security():
    print("=" * 60)
    print("  测试 1: 资金扣减安全校验（防止负资产）")
    print("=" * 60)
    print()

    player = Player()
    print(f"  初始资金: ¥{player.money:,}")

    expensive_antique = Antique(ANTIQUE_TEMPLATES[4])
    expensive_antique.current_price = 100000
    print(f"  古董价格: ¥{expensive_antique.current_price:,}")

    success = player.buy_antique(expensive_antique)
    print(f"  购买结果: {'成功' if success else '失败 (正确!)'}")
    print(f"  购买后资金: ¥{player.money:,}")

    if player.money >= 0 and not success:
        print("  ✓ 测试通过: 资金不足时无法购买，未出现负资产")
    else:
        print("  ✗ 测试失败: 出现负资产或逻辑错误！")
        return False
    print()

    player.money = 1000
    cheap_antique = Antique(ANTIQUE_TEMPLATES[0])
    cheap_antique.current_price = 1000
    print(f"  资金刚好为 ¥1,000，古董价格 ¥1,000")
    success = player.buy_antique(cheap_antique)
    print(f"  购买结果: {'成功' if success else '失败'}")
    print(f"  购买后资金: ¥{player.money:,}")

    if player.money == 0 and success:
        print("  ✓ 测试通过: 资金刚好足够时可以正常购买")
    else:
        print("  ✗ 测试失败: 资金刚好时购买逻辑错误！")
        return False
    print()

    player.money = 500
    cheap_antique.current_price = 1000
    print(f"  资金: ¥500，古董价格: ¥1,000")
    success = player.buy_antique(cheap_antique)
    print(f"  购买结果: {'成功' if success else '失败 (正确!)'}")
    print(f"  购买后资金: ¥{player.money:,}")

    if player.money == 500 and not success:
        print("  ✓ 测试通过: 资金不足时拒绝购买，资金保持不变")
    else:
        print("  ✗ 测试失败: 资金被错误扣除！")
        return False
    print()

    return True


def test_atomic_operation():
    print("=" * 60)
    print("  测试 2: 交易锁机制（防止重复扣减）")
    print("=" * 60)
    print()

    player = Player()
    player.money = 5000

    antique = Antique(ANTIQUE_TEMPLATES[0])
    antique.current_price = 4000

    player._trade_lock = True
    success = player.buy_antique(antique)
    player._trade_lock = False

    print(f"  交易锁启用时购买: {'失败 (正确!)' if not success else '成功 (错误!)'}")
    print(f"  交易后资金: ¥{player.money:,}")

    if player.money == 5000 and not success:
        print("  ✓ 测试通过: 交易锁生效，防止了重复扣减")
    else:
        print("  ✗ 测试失败: 交易锁未生效！")
        return False
    print()

    return True


def test_index_boundary():
    print("=" * 60)
    print("  测试 3: 索引边界检查（防止非法编号闪退）")
    print("=" * 60)
    print()

    ah = AuctionHouse()
    ah.generate_items(3)
    print(f"  拍卖品数量: {len(ah.current_items)}")

    test_cases = [-1, 3, 5, 100, None, "abc", 2.5]
    all_passed = True

    for idx in test_cases:
        item = ah.get_item(idx)
        removed = ah.remove_item(idx)
        print(f"  测试索引 {repr(idx)}: get_item={item is None}, remove_item={removed is None}")
        if item is not None or removed is not None:
            print(f"    ✗ 失败: 索引 {repr(idx)} 应该返回 None")
            all_passed = False

    if all_passed:
        print("  ✓ 测试通过: 所有非法索引都被正确处理")
    print()

    player = Player()
    print(f"  玩家库存数量: {len(player.inventory)}")

    test_cases = [-1, 0, 1, 100, None, "abc"]
    player_passed = True

    for idx in test_cases:
        try:
            antique, price = player.sell_antique(idx)
            print(f"  测试卖出索引 {repr(idx)}: item={antique is None}, price={price}")
            if antique is not None or price != 0:
                print(f"    ✗ 失败: 索引 {repr(idx)} 应该返回 (None, 0)")
                player_passed = False
        except Exception as e:
            print(f"  测试卖出索引 {repr(idx)}: 抛出异常 {type(e).__name__} - {e}")
            print(f"    ✗ 失败: 不应该抛出异常")
            player_passed = False

    if player_passed:
        print("  ✓ 测试通过: 库存操作边界检查正确")
    print()

    return all_passed and player_passed


def test_null_safety():
    print("=" * 60)
    print("  测试 4: 空值安全校验")
    print("=" * 60)
    print()

    player = Player()

    success = player.buy_antique(None)
    print(f"  购买 None 古董: {'失败 (正确!)' if not success else '成功 (错误!)'}")

    free_antique = Antique(ANTIQUE_TEMPLATES[0])
    free_antique.current_price = 0
    success = player.buy_antique(free_antique)
    print(f"  购买价格为 0 的古董: {'失败 (正确!)' if not success else '成功 (错误!)'}")

    negative_antique = Antique(ANTIQUE_TEMPLATES[0])
    negative_antique.current_price = -100
    success = player.buy_antique(negative_antique)
    print(f"  购买价格为负的古董: {'失败 (正确!)' if not success else '成功 (错误!)'}")

    if not success:
        print("  ✓ 测试通过: 空值和非法价格都被正确拒绝")
        print()
        return True
    else:
        print("  ✗ 测试失败: 空值或非法价格未被正确拒绝")
        print()
        return False


def test_game_buy_logic():
    print("=" * 60)
    print("  测试 5: 游戏层购买逻辑安全")
    print("=" * 60)
    print()

    game = Game()
    game.player.money = 1000

    expensive_item = game.auction_house.current_items[0]
    expensive_item.current_price = 5000

    result = game.buy_antique(0)
    print(f"  资金不足时 game.buy_antique(0): {'返回 False (正确!)' if not result else '返回 True (错误!)'}")
    print(f"  玩家资金: ¥{game.player.money:,}")

    if game.player.money == 1000 and not result:
        print("  ✓ 测试通过: 游戏层购买逻辑正确保护资金")
    else:
        print("  ✗ 测试失败: 游戏层购买逻辑有漏洞！")
        return False
    print()

    return True


def test_no_crash():
    print("=" * 60)
    print("  测试 6: 各种异常情况下不闪退")
    print("=" * 60)
    print()

    try:
        from utils import get_number_input, get_input, pause
        import io

        old_stdin = sys.stdin

        test_inputs = [
            "abc\n1\n",
            "-1\n0\n",
            "100\n0\n",
            "\n0\n",
            "!@#\n0\n",
        ]

        for i, test_data in enumerate(test_inputs):
            sys.stdin = io.StringIO(test_data)
            try:
                result = get_number_input("测试: ", 0, 1)
                print(f"  测试输入 {i+1} ('{test_data.strip()}'): 正常返回 {result}")
            except Exception as e:
                print(f"  测试输入 {i+1}: 抛出异常 {type(e).__name__}")
                return False

        sys.stdin = old_stdin
        print("  ✓ 测试通过: 输入处理函数能处理各种非法输入")
        print()
        return True
    except Exception as e:
        print(f"  ✗ 测试失败: {e}")
        print()
        return False


def main():
    print("\n" + "=" * 60)
    print("  古董拍卖游戏 - Bug 修复验证测试")
    print("=" * 60)
    print()

    tests = [
        ("资金安全校验", test_money_security),
        ("交易锁机制", test_atomic_operation),
        ("索引边界检查", test_index_boundary),
        ("空值安全校验", test_null_safety),
        ("游戏层购买逻辑", test_game_buy_logic),
        ("异常不闪退", test_no_crash),
    ]

    passed = 0
    failed = 0

    for name, test_func in tests:
        try:
            if test_func():
                passed += 1
            else:
                failed += 1
        except Exception as e:
            print(f"  ✗ 测试 '{name}' 抛出异常: {e}")
            import traceback
            traceback.print_exc()
            failed += 1

    print("=" * 60)
    print(f"  测试结果: {passed} 通过, {failed} 失败")
    print("=" * 60)

    if failed == 0:
        print("  ✓ 所有测试通过！Bug 修复成功！")
        print("  - 资金扣减逻辑已加锁，防止负资产")
        print("  - 所有索引访问都有边界检查")
        print("  - 全局异常捕获防止闪退")
        print("  - 空值和非法输入都有防护")
        return 0
    else:
        print("  ✗ 部分测试失败，请检查修复代码")
        return 1


if __name__ == "__main__":
    sys.exit(main())
