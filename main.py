"""Entry for make.fun bounty "Sorry, I Heard That Wrong".

The program writes one line to /output/entry.txt: the apology a smart
speaker gives its owner after mishearing a command. The line is a fixed,
deterministic string (no network, no randomness), at most 140 characters.
"""

# The entry line. The speaker misheard "ten minutes" as "ten men" and,
# being a diligent device, carried out the misheard order anyway.
ENTRY = (
    "Sorry \u2014 I heard 'set a timer for ten minutes' as "
    "'set a timer for ten men.' The ten men arrive in ten minutes. "
    "I have no information."
)


def main() -> None:
    """Write the entry line to /output/entry.txt."""
    if not (1 <= len(ENTRY) <= 140):
        raise ValueError(f"entry is {len(ENTRY)} chars, must be 1-140")
    if not ENTRY.strip():
        raise ValueError("entry must not be only whitespace")
    output_path = "/output/entry.txt"
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
