"""Maintain IP request counts over a moving time window."""


def update_access_log(log, counts, i, j, now, window_size):
    """Update counts in place and return the next i and j positions.

    Requires time-sorted entries, nondecreasing now, a positive window size,
    and counts and pointers carried forward from the preceding call.
    """
    # Add each newly arrived request once. i is the first unprocessed index.
    while i < len(log) and log[i][0] <= now:
        ip = log[i][1]
        counts[ip] = counts.get(ip, 0) + 1
        i = i + 1

    # The active interval is (now - window_size, now], excluding the cutoff.
    while j < i and log[j][0] <= now - window_size:
        ip = log[j][1]
        counts[ip] = counts[ip] - 1
        if counts[ip] == 0:
            del counts[ip]
        j = j + 1

    return i, j


def main():
    # A, B, and C stand in for IP addresses; timestamps are seconds.
    log = [(0, "A"), (2, "B"), (5, "A"), (8, "C"),
           (10, "B"), (12, "A"), (14, "C")]
    counts = {}
    i = 0
    j = 0
    window_size = 10

    for now in [8, 12, 22, 24]:
        i, j = update_access_log(log, counts, i, j, now, window_size)
        print("Current time:", now)
        print("Counters:", counts)
        print("Pointer i:", i)
        print("Pointer j:", j)
        print("Unique IP addresses:", len(counts))
        print()


if __name__ == "__main__":
    main()
