"""One Packet, One Genius Upgrade.

Writes one vivid sentence to /output/entry.txt: the single best real-world
upgrade that turns a packet of instant noodles into a restaurant-grade bowl.
"""

ENTRY = (
    "Whisk a ladle of the cloudy noodle water back into the broth before "
    "serving \u2014 the starch turns thin soup into silk that clings to "
    "every strand, rich as a slow-simmered stock."
)


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
