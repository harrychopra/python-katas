from datetime import date, timedelta


def format_date(d: date) -> str:
    return f"{d.day:02}.{d.month:02}.{d.year}"


def write_report(
    filename: str,
    screen_time: list[tuple[date, list[int]]],
) -> None:
    total_mins = sum(int(mn) for _, mins in screen_time for mn in mins)
    avg_mins_pd = total_mins / len(screen_time)

    with open(filename, "w", encoding="utf-8") as f:
        (start_date, _), (end_date, _) = screen_time[0], screen_time[-1]
        f.write(f"Time period: {format_date(start_date)}-{format_date(end_date)}\n")
        f.write(f"Total minutes: {total_mins}\n")
        f.write(f"Average minutes: {avg_mins_pd:.1f}\n")
        f.writelines(
            f"{format_date(dt)}: {'/'.join(str(mn) for mn in mns)}\n"
            for dt, mns in screen_time
        )


def main() -> None:
    filename = input("Filename: ")
    start_date_str = input("Starting date: ")
    days = int(input("How many days: "))
    print("Please type in screen time in minutes on each day (TV computer mobile): ")

    d, m, y = map(int, start_date_str.split("."))
    start_date = date(y, m, d)

    screen_time: list[tuple[date, list[int]]] = []

    for i in range(days):
        curr_date = start_date + timedelta(i)
        mins = input(f"Screen time {format_date(curr_date)}: ")
        screen_time.append((curr_date, [int(mn) for mn in mins.strip().split(" ")]))

    write_report(filename, screen_time)
    print("Data stored in file", filename)


main()
