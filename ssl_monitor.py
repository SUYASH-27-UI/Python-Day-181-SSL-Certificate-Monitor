
import ssl
import socket
import csv
from datetime import datetime, timezone
from concurrent.futures import ThreadPoolExecutor, as_completed

def check_certificate(host):
    try:
        context = ssl.create_default_context()

        with socket.create_connection((host, 443), timeout=10) as connection:
            with context.wrap_socket(
                connection,
                server_hostname=host
            ) as secure_socket:

                certificate = secure_socket.getpeercert()

        expiry_text = certificate["notAfter"]

        expiry_date = datetime.strptime(
            expiry_text,
            "%b %d %H:%M:%S %Y %Z"
        )

        current_time = datetime.now(timezone.utc).replace(tzinfo=None)
        days_left = (expiry_date - current_time).days

        if days_left < 0:
            status = "EXPIRED"
        elif days_left <= 30:
            status = "EXPIRING SOON"
        else:
            status = "VALID"

        return [
            host,
            expiry_date.strftime("%Y-%m-%d"),
            days_left,
            status
        ]

    except Exception as error:
        return [host, "N/A", "N/A", f"ERROR: {error}"]


def main():
    try:
        with open("websites.txt", "r") as file:
            hosts = [
                line.strip()
                for line in file
                if line.strip()
            ]

    except FileNotFoundError:
        print("websites.txt file not found!")
        return

    if not hosts:
        print("No websites found!")
        return

    results = []

    print("\nChecking SSL certificates...\n")

    with ThreadPoolExecutor(max_workers=5) as executor:
        tasks = [
            executor.submit(check_certificate, host)
            for host in hosts
        ]

        for task in as_completed(tasks):
            result = task.result()
            results.append(result)

            print(
                f"{result[0]} | "
                f"Expiry: {result[1]} | "
                f"Days Left: {result[2]} | "
                f"Status: {result[3]}"
            )

    with open("ssl_report.csv", "w", newline="") as file:
        writer = csv.writer(file)

        writer.writerow([
            "Website",
            "Expiry Date",
            "Days Remaining",
            "Status"
        ])

        writer.writerows(results)

    print("\nReport saved as ssl_report.csv")


if __name__ == "__main__":
    main()
