#!/usr/bin/env python3
from os import stat_result
import sys
import bcrypt


def main():
    pw = sys.stdin.read().rstrip("\n")
    if not pw:
        sys.exit("No password provided on input")
    pw_bytes = pw.encode("utf-8")
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(pw_bytes, salt)

    with open("password.txt", "wb") as f:
        f.write(hashed)
    print("Your crypted password is: ", hashed)


if __name__ == "__main__":
    main()
