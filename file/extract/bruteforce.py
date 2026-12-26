'''
Forage AIG Cybersecurity Program
Bruteforce starter template
'''

from zipfile import ZipFile, BadZipFile

# Attempts to extract the zip file using the given password.
# Returns True if successful, False otherwise.
def attempt_extract(zf_handle, password):
    try:
        zf_handle.extractall(pwd=password)
        return True
    except Exception:
        return False


def main():
    print("[+] Beginning bruteforce ")
    with ZipFile('enc.zip') as zf:
        with open('rockyou.txt', 'rb') as f:
            for line in f:
                password = line.strip()  # Remove newline/whitespace characters

                if attempt_extract(zf, password):
                    print(f"[+] Password found: {password.decode()}")
                    return  # Exit once the correct password is found

    print("[+] Password not found in list")


if __name__ == "__main__":
    main()
