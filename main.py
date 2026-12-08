"""Entry for make.fun's "One Sentence That Fixes Coding Agents".

The program writes ONE sentence (1-200 characters) to /output/entry.txt:
a system prompt line for AI coding agents that closes the verification
loop agents most often skip -- run the tests before declaring done, and
name anything unverified instead of claiming success.
"""
import os

SENTENCE = "Before you claim a task is done, run the relevant tests and quote the result; name anything you could not verify instead of claiming success."


def main():
    # 141 characters: pastes into a system prompt / CLAUDE.md unchanged.
    assert 1 <= len(SENTENCE) <= 200, "sentence must be 1-200 characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(SENTENCE)
    # make.fun collects outputs as another user: leave the file world-readable
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
