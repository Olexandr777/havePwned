import hashlib
import requests

password = "12345"

sha1 = hashlib.sha1(password.encode).hexdigest().upper()

prefix, suffix = sha1[:5], sha1[5:]

r = requests.get(f"https://api.pwnedpasswords.com/range{prefix, suffix}", timeout = 10)

for line in r.text.strip().splitlines():
  tail, count = line.strip().split(":")
  if tail.strip() == siffix:
    print(f"pwd {count} times")
  break
else:

print (" hash not found in pwned base over api")
