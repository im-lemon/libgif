from PIL import Image
from pathlib import Path
from logging import warning

def toframes(images: list[str]) -> list[Image.Image]|None:

    """Convert a list of image paths to Images (compatible frames)\n
    returns None if the list is empty.

    Args:
        images: The list of paths to convert."""

    l = []
    if not images == []:
        for frame in images:
            i = Image.open(Path(__file__) / frame)
            l.append(i)

        return l
    else:
        warning(
            "Frames list is empty, GIF creation will fail."
        )
        return None