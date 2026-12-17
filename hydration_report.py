import json
from datetime import date, timedelta
from pathlib import Path

file = Path(__file__).with_name("hydration_history.json")


def load():
    if not file.exists():
        return {"target": 2000, "days": {}}

    with file.open(encoding="utf-8") as f:
        data = json.load(f)

    if not isinstance(data, dict) or not isinstance(data.get("days"), dict):
        raise ValueError
    if type(data.get("target")) is not int or data["target"] <= 0:
        raise ValueError
    for day, total in data["days"].items():
        if date.fromisoformat(day).isoformat() != day:
            raise ValueError
        if type(total) is not int or total < 0:
            raise ValueError
    return data


def save(data):
    temp = file.with_suffix(".tmp")
    temp.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    temp.replace(file)


def amount(prompt):
    while True:
        try:
            num = int(input(prompt))
            if 0 < num <= 1_000_000:
                return num
        except ValueError:
            pass
        print("Enter a whole number from 1 to 1000000 ml.")


def show(data, today, count):
    target = data["target"]
    days = data["days"]
    total = 0
    goals = 0
    streak = 0
    best = 0
    print(f"\nDaily target: {target} ml")
    for n in range(count - 1, -1, -1):
        day = today - timedelta(days=n)
        num = days.get(day.isoformat(), 0)
        total += num
        left = max(0, target - num)
        percent = num * 100 // target
        filled = min(20, percent // 5)
        bar = "#" * filled + "-" * (20 - filled)
        print(f"{day:%a %Y-%m-%d} [{bar}] {num} ml  {percent}%  {left} ml left")
        if num >= target:
            goals += 1
            streak += 1
            if streak > best:
                best = streak
                end = day
        else:
            streak = 0

    if count == 7:
        tenths = (total * 10 + 3) // 7
        print(f"Daily average: {tenths // 10}.{tenths % 10} ml")
        print(f"Goal reached: {goals}/7 days")
        if best:
            start = end - timedelta(days=best - 1)
            print(f"Longest goal streak: {best} ({start:%a %b %d} to {end:%a %b %d})")


def main():
    try:
        data = load()
    except (OSError, ValueError, RecursionError):
        print("Could not read hydration_history.json. Check the file and try again.")
        return

    while True:
        print(f"\nWeekly Hydration Progress Report | Target: {data['target']} ml")
        print("1. Set daily target\n2. Add water\n3. Show today\n4. Last seven days\n5. Exit")
        choice = input("Choose an option: ").strip()
        if choice == "1":
            data["target"] = amount("Daily target (ml): ")
        elif choice == "2":
            num = amount("Water consumed (ml): ")
            today = date.today()
            day = today.isoformat()
            days = data["days"]
            days[day] = days.get(day, 0) + num
        elif choice == "3":
            show(data, date.today(), 1)
            continue
        elif choice == "4":
            show(data, date.today(), 7)
            continue
        elif choice == "5":
            break
        else:
            print("Choose a number from 1 to 5.")
            continue

        try:
            save(data)
        except OSError:
            print("Could not save the change. Check file permissions.")
            return
        if choice == "2":
            show(data, today, 1)


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print()
