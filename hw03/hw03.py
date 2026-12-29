import sys
from pathlib import Path
from colorama import Fore, Style, init


def print_tree(directory: Path, prefix: str = "") -> None:
    """Рекурсивно виводить дерево піддиректорій і файлів."""
    try:
        # Сортуємо елементи: спочатку директорії, потім файли (за алфавітом)
        entries = sorted(
            directory.iterdir(),
            key=lambda p: (not p.is_dir(), p.name.lower()),
        )
    except PermissionError:
        print(f"{prefix}{Fore.RED}└── [немає доступу: {directory.name}]{Style.RESET_ALL}")
        return

    total = len(entries)
    for index, entry in enumerate(entries):
        is_last = index == total - 1
        connector = "┗━ " if is_last else "┣━ "
        next_prefix = f"{prefix}   " if is_last else f"{prefix}┃  "

        if entry.is_dir():
            print(f"{prefix}{connector}{Fore.BLUE}📂{entry.name}{Style.RESET_ALL}")
            print_tree(entry, next_prefix)
        else:
            print(f"{prefix}{connector}{Fore.GREEN}📜{entry.name}{Style.RESET_ALL}")


def main() -> None:
    init(autoreset=True)

    if len(sys.argv) < 2:
        print(f"{Fore.RED}Помилка: вкажіть шлях до директорії. Приклад: python hw03.py ./picture{Style.RESET_ALL}")
        sys.exit(1)

    # Підтримує і відносні, і абсолютні шляхи
    target_path = Path(sys.argv[1]).expanduser().resolve()

    if not target_path.exists():
        print(f"{Fore.RED}Помилка: шлях не існує -> {target_path}{Style.RESET_ALL}")
        sys.exit(1)

    if not target_path.is_dir():
        print(f"{Fore.RED}Помилка: вказаний шлях не є директорією -> {target_path}{Style.RESET_ALL}")
        sys.exit(1)

    print(f"{Fore.CYAN}📦{target_path.name}{Style.RESET_ALL}")
    print_tree(target_path)


if __name__ == "__main__":
    main()