import os
import sys


def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')


def print_header(title):
    clear_screen()
    print("=" * 60)
    print(f"  {title}")
    print("=" * 60)
    print()


def print_separator(char="─"):
    print(char * 60)


def get_input(prompt, valid_options=None):
    while True:
        try:
            choice = input(f"\n{prompt}").strip()
            if valid_options:
                if choice in valid_options:
                    return choice
                print(f"  无效输入，请选择: {', '.join(valid_options)}")
            else:
                if choice:
                    return choice
        except EOFError:
            print("\n  输入被中断，请重新输入")
        except KeyboardInterrupt:
            print("\n  检测到中断，如需退出请使用菜单选项")
        except Exception as e:
            print(f"  输入错误: {e}，请重新输入")


def get_number_input(prompt, min_val, max_val):
    while True:
        try:
            raw_input = input(f"\n{prompt}").strip()
            if not raw_input:
                print(f"  请输入 {min_val} 到 {max_val} 之间的数字")
                continue
            choice = int(raw_input)
            if min_val <= choice <= max_val:
                return choice
            print(f"  请输入 {min_val} 到 {max_val} 之间的数字")
        except ValueError:
            print("  请输入有效的数字，不要输入字母或符号")
        except EOFError:
            print("\n  输入被中断，请重新输入")
        except KeyboardInterrupt:
            print("\n  检测到中断，如需退出请使用菜单选项")
        except Exception as e:
            print(f"  输入错误: {e}，请重新输入")


def pause():
    try:
        input("\n  按回车键继续...")
    except (EOFError, KeyboardInterrupt):
        print()
        pass
    except Exception:
        pass


def safe_input(prompt):
    try:
        return input(prompt)
    except (EOFError, KeyboardInterrupt):
        return ""
    except Exception:
        return ""


def print_money(amount):
    return f"¥{amount:,}"


def slow_print(text, delay=0.03):
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        import time
        time.sleep(delay)
    print()
