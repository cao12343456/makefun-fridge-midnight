import os

ENTRY = 'At midnight I hum a little louder, hoping the leftover cake hears me guarding it from the human who swore, at dinner, that he was absolutely done eating.'


def main():
    out = "/output"
    try:
        os.makedirs(out, exist_ok=True)
    except OSError:
        out = "output"
        os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
