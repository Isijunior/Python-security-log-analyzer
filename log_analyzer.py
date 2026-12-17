failed_attempts = 0
successful_attempts = 0

failed_by_ip = {}
failed_by_user = {}

with open("security.log", "r") as file:

    for line in file:

        parts = line.split()

        if len(parts) < 5:
            print("WARNING: Incomplete log entry skipped:", line.strip())
            continue

        try:
            username = parts[2].split("=")[1]
            ip = parts[3].split("=")[1]
            status = parts[4].split("=")[1]

        except IndexError:
            print("WARNING: Invalid log entry skipped:", line.strip())
            continue

        if not username or not ip or not status:
            print("WARNING: Empty field detected. Log entry skipped:", line.strip())
            continue

        if status not in ("FAILED", "SUCCESS"):
            print("WARNING: Unknown login status. Log entry skipped:", line.strip())
            continue

        print("Username:", username)
        print("IP Address:", ip)
        print("Login Status:", status)

        if status == "FAILED":
            failed_attempts += 1

            failed_by_ip[ip] = failed_by_ip.get(ip, 0) + 1
            failed_by_user[username] = failed_by_user.get(username, 0) + 1

        elif status == "SUCCESS":
            successful_attempts += 1

        print("-------------------------")

print("\nLOGIN SUMMARY")
print("Failed attempts:", failed_attempts)
print("Successful attempts:", successful_attempts)

print("\nFAILED ATTEMPTS BY IP ADDRESS")

for ip, count in failed_by_ip.items():
    print(ip, ":", count)

print("\nSUSPICIOUS IP ADDRESS")

for ip, count in failed_by_ip.items():

    if count >= 3:
        print(ip, "has", count, "failed login attempts")

print("\nFAILED ATTEMPTS BY USERNAME")

for username, count in failed_by_user.items():
    print(username, ":", count)


total_attempts = failed_attempts + successful_attempts

suspicious_ip_count = 0

for ip, count in failed_by_ip.items():
    if count >= 3:
        suspicious_ip_count += 1

repeated_account_count = 0

for username, count in failed_by_user.items():
    if count >= 3:
        repeated_account_count += 1

print("\nSECURITY INVESTIGATION REPORT")
print("-----------------------------")

print("Total login attempts:", total_attempts)
print("Successful logins:", successful_attempts)
print("Failed logins:", failed_attempts)

print("Suspicious IP addresses:", suspicious_ip_count)
print("Accounts with repeated failures:", repeated_account_count)

print("\nRECOMMENDATION")

if suspicious_ip_count > 0:
    print("Investigate IP addresses with repeated failed login attempts.")

if repeated_account_count > 0:
    print("Review accounts experiencing repeated login failures.")

if suspicious_ip_count == 0 and repeated_account_count == 0:
    print("No repeated login failures detected.")
