from game import Game
from utils import print_header, print_separator, get_input, pause, clear_screen


def show_intro():
    print_header("古董拍卖与鉴定模拟游戏")
    print("  欢迎来到古董世界！")
    print()
    print("  游戏规则:")
    print("  - 你有 50000 元启动资金")
    print("  - 目标是在 30 天内通过买卖古董获得最大利润")
    print("  - 每天可以在拍卖行购买古董")
    print("  - 使用放大镜和刮擦测试来判断古董真伪")
    print("  - 真品卖出会赚钱，赝品卖出会亏损")
    print()
    print("  鉴定工具:")
    print("  - 放大镜: 查看古董细节描述 (每天恢复 2 次, 最多 5 次)")
    print("  - 刮擦测试: 更深入的材质检测 (每天恢复 1 次, 最多 3 次)")
    print()
    print("  声望系统:")
    print("  - 成功卖出真品 +10 声望 (稀有度有加成)")
    print("  - 卖出赝品 -8 声望")
    print("  - 更高声望可解锁稀有/史诗/传说级古董")
    print()
    print("  提示: 真品概率约 45%，稀有古董风险更高！")
    print_separator()
    pause()


def global_exception_handler(exc_type, exc_value, exc_traceback):
    print("\n" + "=" * 60)
    print("  游戏发生异常，但已被安全捕获：")
    print(f"  错误类型: {exc_type.__name__}")
    print(f"  错误信息: {exc_value}")
    print("=" * 60)
    print("  游戏将尝试继续运行...")
    print("=" * 60)
    try:
        pause()
    except Exception:
        pass


import sys
sys.excepthook = global_exception_handler


def main():
    try:
        clear_screen()
        show_intro()

        game = Game()
        game.main_menu()

        print("\n  感谢游玩！再见！")
    except KeyboardInterrupt:
        print("\n\n  游戏被中断，正在安全退出...")
        print("  感谢游玩！再见！")
    except Exception as e:
        print(f"\n\n  游戏发生错误: {e}")
        print("  正在安全退出...")
        try:
            pause()
        except Exception:
            pass


if __name__ == "__main__":
    main()
