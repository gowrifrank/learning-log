# Two study books that keep growing

| Book | Read on a computer or print (A4) | Read on a phone |
|---|---|---|
| **Robots From Zero**: robotics and physical AI, from the first day to expert | [pdf/Robotics-Physical-AI-Zero-to-Expert.pdf](pdf/Robotics-Physical-AI-Zero-to-Expert.pdf) | [phone edition](pdf/Robotics-Physical-AI-Zero-to-Expert-Phone.pdf) |
| **Python From Zero**: from "what is Python?" to high-level data structures and algorithms | [pdf/Python-Zero-to-DSA-Expert.pdf](pdf/Python-Zero-to-DSA-Expert.pdf) | [phone edition](pdf/Python-Zero-to-DSA-Expert-Phone.pdf) |

GitHub shows only a part of a large PDF. Use the download button at the top right of the file page.

## How a topic gets better

1. Write the wish into [TOPICS.md](TOPICS.md), or tell the AI that helps you: "improve chapter 53, I did not understand …".
2. The chapter is a plain text file: `robotics/NN-name.md` or `python/NN-name.md`. Change it, or add a new file with a free number.
3. Add one line to `robotics/CHANGES.md` or `python/CHANGES.md`. It appears on the page "What's new" in the PDF.
4. Check the programs, then build:

```sh
cd books
uv run --with numpy python check_books.py robotics 53 --fix        # runs the programs of chapter 53 and writes what they print
uv run --with markdown --with pygments --with pikepdf python build_books.py       # A4 and phone edition of both books
```

5. Commit and push. The links above always show the newest edition; its date is on the cover.

The building blocks for chapters (stories, quiz, drawings, trees, bars) are explained at the top of `build_books.py`.

An independent study book, not made, checked or supported by NVIDIA. Product names belong to their owners.
