import argparse
from pathlib import Path
import shutil


def parse_commands():
    parser = argparse.ArgumentParser(description="Рекурсивне копіювання та сортування файлів")
    parser.add_argument("source", help="Шлях до вихідної директорії")
    parser.add_argument("dest", nargs="?", default="dist", help="Шлях до директорії призначення")

    return parser.parse_args()


def copy_files_recursive(source_dir, dest_dir):
    try:
        if not source_dir.exists() or not source_dir.is_dir():
            print(f"Помилка: Шлях {source_dir} не знайдено або це не директорія.")
            return
        
        for item in source_dir.iterdir():
            try:
                if item.is_dir():
                    copy_files_recursive(item, dest_dir)
                elif item.is_file():
                    copy_file_to_dest(item, dest_dir)

            except PermissionError:
                print(f"Відмовлено у доступі до: {item}")

            except Exception as e:
                print(f"Непередбачена помилка при обробці {item}: {e}")
                
    except Exception as e:
        print(f"Критична помилка: {e}")


def copy_file_to_dest(file_path, dest_root):
    extension = file_path.suffix.lower().strip('.') 

    if not extension:
        extension = "unknown"
    
    target_dir = dest_root / extension
    target_dir.mkdir(parents=True, exist_ok=True)
    shutil.copy2(file_path, target_dir / file_path.name)


if __name__ == "__main__":
    args = parse_commands()
    source = Path(args.source)
    dest = Path(args.dest)
    dest.mkdir(parents=True, exist_ok=True)
    print(f"Починаємо копіювання з {source} до {dest}...")
    copy_files_recursive(source, dest)
    print("Готово!")