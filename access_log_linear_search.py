"""Count an IP address by scanning every access-log entry."""


def count_requests(access_log, target_ip):
    count = 0
    for ip in access_log:
        if ip == target_ip:
            count = count + 1
    return count


def main():
    access_log = ["192.0.2.10", "192.0.2.20", "192.0.2.10",
                  "192.0.2.30", "192.0.2.10", "192.0.2.20"]
    print(count_requests(access_log, "192.0.2.10"))


if __name__ == "__main__":
    main()
