"""Add requests that have occurred by the current time."""


def main():
    # Entries are (time in seconds, IP label), ordered by time.
    log = [(2, "A"), (4, "B"), (6, "A"), (8, "C"), (10, "B")]
    counts = {}
    i = 0
    now = 6

    # i stops at the first request that has not occurred yet.
    while i < len(log) and log[i][0] <= now:
        ip = log[i][1]
        counts[ip] = counts.get(ip, 0) + 1
        i = i + 1

    print("Counters:", counts)
    print("Pointer i:", i)


if __name__ == "__main__":
    main()
