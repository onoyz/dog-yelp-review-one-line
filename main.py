"""Your Dog's One-Line Yelp Review of Living With You."""

LINE = 'Two stars: dinner lands at 6:07 sharp, but vacuuming my own shed fur at 5:40 a.m. is a war crime — still, he keeps a second tennis ball in his coat pocket just for me, so I renew the lease daily.'

def main():
    assert 1 <= len(LINE) <= 199, len(LINE)
    assert "\n" not in LINE and "\r" not in LINE
    import os
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    print(f"Wrote {len(LINE)} chars to /output/entry.txt")

if __name__ == "__main__":
    main()
