from datetime import date, timedelta


def format_date(d: date) -> str:
    day = d.day if d.day > 9 else f"0{d.day}"
    month = d.month if d.month > 9 else f"0{d.month}"
    return f"{day}.{month}.{d.year}"


def write_report(
    filename: str,
    screen_time: list[tuple[date, list[str]]],
    total_mins: int,
    avg_mins_pd: float,
) -> None:
    with open(filename, "w", encoding="utf-8") as f:
        (start_date, _), (end_date, _) = screen_time[0], screen_time[-1]
        f.write(f"Time period: {format_date(start_date)}-{format_date(end_date)}\n")
        f.write(f"Total minutes: {total_mins}\n")
        f.write(f"Average minutes: {avg_mins_pd:.1f}\n")
        f.writelines(f"{format_date(dt)}: {'/'.join(mns)}\n" for dt, mns in screen_time)


def main() -> None:
    filename = input("Filename: ")
    start_date_str = input("Starting date: ")
    days = int(input("How many days: "))
    print("Please type in screen time in minutes on each day (TV computer mobile): ")

    d, m, y = map(int, start_date_str.split("."))
    start_date = date(y, m, d)

    screen_time: list[tuple[date, list[str]]] = []

    count = 0
    while count < days:
        curr_date = start_date + timedelta(count)
        mins = input(f"Screen time {format_date(curr_date)}: ")
        screen_time.append((curr_date, mins.strip().split(" ")))
        count += 1

    total_mins = sum(int(mn) for _, mins in screen_time for mn in mins)
    avg_mins_pd = total_mins / len(screen_time)
    write_report(filename, screen_time, total_mins, avg_mins_pd)
    print("Data stored in file", filename)


main()
