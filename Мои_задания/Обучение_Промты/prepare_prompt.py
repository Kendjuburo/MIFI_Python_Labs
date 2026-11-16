import sys

if len(sys.argv) < 2:
    print("Использование: python prepare_prompt.py <STATE_файл>")
    print("Пример: python prepare_prompt.py STATE_LINAL_TV.md")
    exit(1)

state_filename = sys.argv[1]

with open("POLICY.md", "r", encoding="utf-8") as file:
    policy_text = file.read()

with open("STATE_INDEX.md", "r", encoding="utf-8") as file:
    index_text = file.read()

with open(state_filename, "r", encoding="utf-8") as file:
    state_text = file.read()

    separator_line = "=" * 60

print(separator_line)
print("POLICY.md — вставить ПЕРВЫМ")
print(separator_line)
print(policy_text)
print()

print(separator_line)
print("STATE_INDEX.md — вставить ВТОРЫМ")
print(separator_line)
print(index_text)
print()

print(separator_line)
print(f"{state_filename} — вставить ТРЕТЬИМ")
print(separator_line)
print(state_text)
print()

print(separator_line)
print("Скопируйте три блока выше в чат. Далее укажите:")
print("Режим: STUDY|LECTURE|EXAM | Дисциплина: ... | Тема: ...")
print(separator_line)