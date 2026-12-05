import os
# A quiet Sunday book can bounce hard without changing the trend.

TEXT = "$44,418. Friday's liquidation wick flushed leveraged longs; Sunday short-covering lifts a thin book until returning ETF offers cap the relief—one bounce, no reversal."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")
    print(TEXT)


if __name__ == "__main__":
    main()
