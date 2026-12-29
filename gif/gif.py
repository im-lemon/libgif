import pathlib

from PIL import Image
from logging import error, warning
from .exceptions import GIFError, InvalidFrameType

class GIF:
    def __init__(self, frames: list[Image.Image], name: str = "export", fps: int = 5, loop: bool = True):
        """Create a Gif.
        Args:
            frames: The frames for the GIF
            fps:    The fps of the GIF
            loop:   Wether to loop the GIF
            """
        self.frames = frames
        if self.frames == [] or self.frames == None:
            error("Frames list has no content (or is None), cannot initalize GIF.")
            raise GIFError(
                f"Frames list is empty, has no content, or is None; Cannot initialize GIF."
            )
        
        self.name = name
        self.fps = fps
        self.duration = 1000 / fps
        if loop == True:
            self.loop = 0
        else:
            self.loop = 1

    def __len__(self):
        return len(self.frames)

    def save(self, resize: bool = False):
        for f in self.frames:
            if not isinstance(f, Image.Image):
                raise InvalidFrameType(
                    f"Frames are not valid type (expected Image).\nTIP: Use toframes() to turn file paths into PIL.Images"
                )
        """Save our created GIF.
        Args:
            resize: Wether to resize the frame based off of the first frame in the gif."""
        if resize:
            # Don't modify the user's frame list first.
            f = []
            fr = self.frames[0]
            f.append(fr)
            for frame in self.frames[1:]:
                frame = frame.resize((fr.width, fr.height))
                f.append(frame)
            # We check if the new list is empty, so we don't destroy the user's existing frames. "WE DON'T BREAK USER FRAMES!" - Linus Torvalds.

            if f is not []:
                self.frames = f
            else:
                # Leave the frames alone, but warn.
                warning(
                    "Resizing failed, backup list returned empty; No resize applied\nGIF may have smaller/bigger frames than the first."
                )

        name = pathlib.Path(self.name).stem + '.gif'
        Image.Image.save(self.frames[0], name, "GIF", duration=self.duration,
                         loop=self.loop,
                         append_images=self.frames[1:],
                         save_all=True)

        return self