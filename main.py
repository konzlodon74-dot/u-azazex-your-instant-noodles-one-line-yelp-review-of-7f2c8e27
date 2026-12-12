import os

LINE = (
    "★★☆☆☆ Third time this week he boiled me at 2:47 a.m. in yesterday's "
    "unwashed mug and ate me over a 9 a.m. deadline; somehow I'm still "
    "the one labelled 'instant'."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
