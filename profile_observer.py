"""Python conversion of the profile-picture intersection behavior from script.js.

In the original JavaScript, an IntersectionObserver updates the profile picture
opacity based on whether the header is intersecting the viewport.
"""

from dataclasses import dataclass
from typing import Iterable, List


@dataclass
class Entry:
    """Represents an IntersectionObserverEntry-like event."""

    is_intersecting: bool


@dataclass
class ProfilePicture:
    """Represents a DOM element style object for this conversion."""

    opacity: str = "1"


class ProfileObserver:
    """Python equivalent of the JS IntersectionObserver callback logic."""

    def __init__(self, profile_picture: ProfilePicture, root_margin: str = "0px 0px -50% 0px") -> None:
        self.profile_picture = profile_picture
        self.root_margin = root_margin

    def on_intersection(self, entries: Iterable[Entry]) -> List[str]:
        """Apply the same rule as JS and return opacity values after each event."""
        updates: List[str] = []
        for entry in entries:
            if entry.is_intersecting:
                self.profile_picture.opacity = "1"
            else:
                self.profile_picture.opacity = "0"
            updates.append(self.profile_picture.opacity)
        return updates


def main() -> None:
    picture = ProfilePicture()
    observer = ProfileObserver(picture)

    demo_entries = [
        Entry(is_intersecting=True),
        Entry(is_intersecting=False),
        Entry(is_intersecting=True),
    ]

    updates = observer.on_intersection(demo_entries)
    print(f"rootMargin={observer.root_margin}")
    print("opacity_updates=" + ",".join(updates))


if __name__ == "__main__":
    main()
