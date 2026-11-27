from datetime import datetime, timedelta
import time


def parse_start_time(raw_input: str) -> datetime:
    cleaned = " ".join(raw_input.strip().upper().split())
    now = datetime.now()

    if not cleaned:
        parsed = datetime.strptime("09:30 AM", "%I:%M %p")
        return now.replace(
            hour=parsed.hour, minute=parsed.minute, second=0, microsecond=0
        )

    parts = cleaned.split(" ")
    if len(parts) == 1:
        time_part, period = parts[0], "AM"
    elif len(parts) == 2 and parts[1] in ("AM", "PM"):
        time_part, period = parts[0], parts[1]
    else:
        raise ValueError("Invalid time format")

    if ":" in time_part:
        hour_str, minute_str = time_part.split(":", 1)
        if not (hour_str.isdigit() and minute_str.isdigit()):
            raise ValueError("Invalid time format")
        hour = int(hour_str)
        minute = int(minute_str)
    else:
        if not time_part.isdigit():
            raise ValueError("Invalid time format")
        hour = int(time_part)
        minute = 0

    if not (1 <= hour <= 12 and 0 <= minute <= 59):
        raise ValueError("Hour or minute out of range")

    normalized = f"{hour:02d}:{minute:02d} {period}"
    parsed = datetime.strptime(normalized, "%I:%M %p")
    return now.replace(
        hour=parsed.hour, minute=parsed.minute, second=0, microsecond=0
    )


def format_hms(total_seconds: int) -> str:
    hours, remainder = divmod(max(0, total_seconds), 3600)
    minutes, seconds = divmod(remainder, 60)
    return f"{hours:02d}h : {minutes:02d}m : {seconds:02d}s"


def run_live_counter(start_time: datetime, end_time: datetime) -> None:
    try:
        while True:
            now = datetime.now()
            if now < start_time:
                remaining_to_start = int((start_time - now).total_seconds())
                print(
                    f"\rStarts in : {format_hms(remaining_to_start)}",
                    end="",
                    flush=True,
                )
            elif now < end_time:
                remaining = int((end_time - now).total_seconds())
                elapsed = int((now - start_time).total_seconds())
                print(
                    f"\rRemaining : {format_hms(remaining)}  |  Elapsed : {format_hms(elapsed)}",
                    end="",
                    flush=True,
                )
            else:
                print(
                    f"\rRemaining : 00h : 00m : 00s  |  Shift complete!          ",
                    end="",
                    flush=True,
                )
                break
            time.sleep(1)
        print()
    except KeyboardInterrupt:
        print("\nCounter stopped.")


def main():
    start_input = input("Enter start time (e.g. 10:23 AM): ").strip()
    hours_to_add = 8.5

    try:
        start_time = parse_start_time(start_input)
        end_time = start_time + timedelta(hours=hours_to_add)
        print(f"\nStart Time : {start_time.strftime('%I:%M %p')}")
        print(f"Duration   : {hours_to_add} hours")
        print(f"End Time   : {end_time.strftime('%I:%M %p')}")

        run_live_counter(start_time, end_time)
    except ValueError:
        print(
            "\nInvalid time format! Try inputs like 6, 6:15, 06:15, 10:23 AM, or 2 PM."
        )


if __name__ == "__main__":
    main()
