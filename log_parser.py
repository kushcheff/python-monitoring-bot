def parse_logs(filename="app.log"):
    with open(filename, "r") as f:
        for line in f:
            if "ERROR" in line or "WARN" in line:
                print(line.strip())

if __name__ == "__main__":
    parse_logs()

