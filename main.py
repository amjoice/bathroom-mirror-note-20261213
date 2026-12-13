"""Write one bathroom-mirror note to /output/entry.txt.

The note pairs the most relatable bathroom joke (flossing honestly)
with two morning-care details: coffee is on, and the reader is still
the writer's favorite face.
"""

import os

NOTE = (
    "Morning, gorgeous — floss like you aren't lying to your dentist, "
    "coffee's on, and you're still my favorite face."
)


def main():
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(NOTE + "\n")
    print(NOTE)


if __name__ == "__main__":
    main()
