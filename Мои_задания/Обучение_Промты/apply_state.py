# apply_state.py — БАЗОВЫЙ ВАРИАНТ
# Назначение: заменить указанный STATE содержимым response.txt,
#             сделать backup с версионностью (ДД_ММ_ГГ_V_N),
#             показать git diff, закоммитить.
# Запуск: uv run python apply_state.py STATE_LINAL_TV.md

import sys
import subprocess
import shutil
import os
from datetime import datetime

# Проверка аргумента
if len(sys.argv) < 2:
    print("Использование: uv run python apply_state.py <STATE_файл>")
    exit(1)

state_filename = sys.argv[1]

# Чтение нового STATE из буфера
with open("response.txt", "r", encoding="utf-8") as file:
    new_state_text = file.read()

# Валидация содержимого
if not new_state_text.strip().startswith("# STATE"):
    print("ВНИМАНИЕ: response.txt не начинается с '# STATE'.")
    print("Проверьте, что вы убрали обёртку ```markdown.")
    exit(1)

# Создание имени для backup с версионностью (V_1, V_2 и т.д.)
date_str = datetime.now().strftime("%d_%m_%y")
base_name = state_filename.replace('.md', '')
version = 1

while True:
    backup_name = f"{base_name}_backup_{date_str}_V_{version}.md"
    if not os.path.exists(backup_name):
        break
    version += 1

# Копирование файла (создание backup)
shutil.copy(state_filename, backup_name)
print(f"Backup: {backup_name}")

# Замена содержимого STATE
with open(state_filename, "w", encoding="utf-8") as file:
    file.write(new_state_text)
print(f"{state_filename} заменён.")

# Показ git diff
print(f"\n=== git diff {state_filename} ===")
result = subprocess.run(
    ["git", "diff", state_filename],
    capture_output=True,
    text=True,
    encoding="utf-8"
)
print(result.stdout)

# Запрос на коммит
answer = input("\nЗакоммитить? (y/n): ")

if answer.lower() == "y":
    subprocess.run(["git", "add", state_filename], encoding="utf-8")
    message = f"session {date_str}_V_{version}: update {state_filename}"
    subprocess.run(
        ["git", "commit", "-m", message],
        encoding="utf-8"
    )
    print(f"Закоммичено: {message}")
else:
    print(f"Откат (если нужно): cp {backup_name} {state_filename}")