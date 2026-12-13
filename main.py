# main.py - Kali Version
LIMIT = 3

def get_country(ip):
    if ip.startswith("45."):
        return "Russia"
    if ip.startswith("103."):
        return "China"
    if ip.startswith("91."):
        return "Germany"
    if ip.startswith("192.168.") or ip.startswith("10."):
        return "Local"
    return "Unknown"

def get_risk(cnt, user):
    risk = cnt * 20
    if user == "root":
        risk = risk + 30
    if risk > 100:
        risk = 100
    return risk

logs = []
failed_count = {}

with open("sample.log", "r", encoding="utf-8", errors="ignore") as file:
    lines = file.readlines()

for line in lines:
    if "Failed password" not in line and "Accepted password" not in line:
        continue
    parts = line.split()
    time = parts[2]
    if "Accepted" in line:
        status = "success"
    else:
        status = "failed"
    user = parts[parts.index("for") + 1]
    ip = parts[parts.index("from") + 1]
    logs.append({"time": time, "user": user, "ip": ip, "status": status})
    if status == "failed":
        failed_count[ip] = failed_count.get(ip, 0) + 1

final_logs = []
blocked = []
for item in logs:
    ip = item["ip"]
    cnt = failed_count.get(ip, 0)
    is_attack = cnt >= LIMIT and item["status"] == "failed"
    if is_attack:
        new_status = "suspicious"
        note = "Brute Force detected"
        if ip not in blocked:
            blocked.append(ip)
    elif item["status"] == "success":
        new_status = "success"
        note = "SSH login success"
    else:
        new_status = "failed"
        note = "Wrong password"
    risk = get_risk(cnt, item["user"]) if new_status != "success" else 0
    country = get_country(ip)
    final_logs.append({"time": item["time"], "user": item["user"], "ip": ip, "status": new_status, "note": note, "risk": risk, "country": country})

with open("data.js", "w", encoding="utf-8") as out:
    out.write("const rawLogs = [\n")
    for item in final_logs:
        out.write('  { time: "' + item["time"] + '", user: "' + item["user"] + '", ip: "' + item["ip"] + '", status: "' + item["status"] + '", note: "' + item["note"] + '", risk: ' + str(item["risk"]) + ', country: "' + item["country"] + '" },\n')
    out.write("];\n")

with open("blocked.txt", "w", encoding="utf-8") as f:
    for ip in blocked:
        f.write(ip + "\n")

with open("report.txt", "w", encoding="utf-8") as f:
    f.write("Linux Log Analyzer - Report\n")
    f.write("Total: " + str(len(final_logs)) + "\n")
    f.write("Blocked:\n")
    for ip in blocked:
        f.write(ip + "\n")

print("Done!")
print("Total:", len(final_logs))
print("Failed:", failed_count)
print("Blocked:", blocked)
