"""Remove requests at or before the sliding-window cutoff."""


def main():
    log = [(0, "A"), (2, "B"), (5, "A"), (8, "C")]
    counts = {"A": 2, "B": 1, "C": 1}
    i = 4
    j = 0
    now = 12
    window_size = 10

    # j advances past expired entries; i marks the end of processed entries.
    while j < i and log[j][0] <= now - window_size:
        ip = log[j][1]
        counts[ip] = counts[ip] - 1
        # Keep only active IPs so len(counts) gives their distinct count.
        if counts[ip] == 0:
            del counts[ip]
        j = j + 1

    print("Counters:", counts)
    print("Pointer j:", j)


if __name__ == "__main__":
    main()
