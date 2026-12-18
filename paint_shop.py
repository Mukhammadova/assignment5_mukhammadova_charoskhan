import json
from math import ceil


def parse_line(line):
    clean_line = line.rstrip("\r\n")
    parts = clean_line.split(",")
    if len(parts) != 2:
        raise ValueError("expected 2 values")

    colour = parts[0].strip().lower()
    litres_str = parts[1].strip()

    if not litres_str.isdigit():
        raise ValueError("litres must be a whole number")

    litres = int(litres_str)
    if litres < 1 or litres > 100:
        raise ValueError("litres must be from 1 to 100")

    row_entry = (colour, litres)
    return row_entry


def vans_needed(litres):
    return ceil(litres / 30)


def load_totals(filename):
    try:
        with open(filename, "r", encoding="utf-8") as f:
            totals_map = json.load(f)
            return totals_map
    except FileNotFoundError:
        return {}


if __name__ == "__main__":
    totals = load_totals("totals.json")
    lines = []
    found = True

    try:
        with open("today.csv", "r", encoding="utf-8") as f:
            f.readline()  # Skip header
            for line in f:
                lines.append(line)
    except FileNotFoundError:
        print("File today.csv not found")
        found = False

    if found:
        accepted = 0
        rejected = 0
        today_litres = 0
        errors = []

        for line_num, line in enumerate(lines, start=2):
            if line.strip() == "":
                continue
            try:
                colour, litres = parse_line(line)
                totals[colour] = totals.get(colour, 0) + litres
                today_litres += litres
                accepted += 1
            except ValueError as error:
                rejected += 1
                errors.append(f"line {line_num}: {error}")

        with open("errors.txt", "w", encoding="utf-8") as f:
            for err in errors:
                f.write(err + "\n")

        with open("totals.json", "w", encoding="utf-8") as f:
            json.dump(totals, f, indent=2)

        with open("history.txt", "a", encoding="utf-8") as f:
            f.write(f"{accepted} accepted, {rejected} rejected, {today_litres} litres\n")

        print(f"Accepted orders: {accepted}")
        print(f"Rejected orders: {rejected}")
        print(f"Litres today: {today_litres}")
        print(f"Vans needed: {vans_needed(today_litres)}")

        if not totals:
            print("Totals: none")
        else:
            print("Totals:")
            top_colour = None
            top_litres = -1
            for colour, amount in totals.items():
                print(f"  {colour}: {amount}")
                if amount > top_litres:
                    top_litres = amount
                    top_colour = colour
            print(f"Top colour: {top_colour} ({top_litres} litres)")
