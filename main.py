import os
LINE = 'Toast a soft bun, smash a salted patty thin till lacy, melt American cheese, add pickles, onion, ketchup and mustard, eat hot and dripping.'
def main():
    out = "/output/entry.txt" if os.path.isdir("/output") else "entry.txt"
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(out, 0o644)
    print(LINE)
if __name__ == "__main__":
    main()
