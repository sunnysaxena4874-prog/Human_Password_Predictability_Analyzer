from getpass import getpass
from models.risk_assessment import self_check, ADVICE

if __name__ == "__main__":
    for line in self_check(getpass("Test password (hidden, not saved): ")) + ADVICE:
        print("-", line)
