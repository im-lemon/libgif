import pathlib

from PIL import Image
from logging import error
from .exceptions import GIFError, InvalidFrameType

class GIF:
    def __init__(self, frames: list[Image.Image], name: str = "export", fps: int = 5, loop: bool = True):
        """Create a Gif.
        Args:
            frames: The frames for the GIF | A list of PIL Images.
            name:   The name for the GIF   | A string containing the name of the gif (default: \"export.gif\").
            fps:    The fps of the GIF     | How many frames per seconds the gif shows (default: 5)
            loop:   Wether to loop the GIF | A boolean that decides wether the gif loops.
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

    def save(self):
        for frame in self.frames:
            if type(frame) != Image.Image:
                raise InvalidFrameType(
                    f"Frames are not valid type (expected Image).\nTIP: Use toframes() to turn file paths into PIL.Images"
                )
        """Save our created GIF."""
        name = pathlib.Path(self.name).stem + '.gif'
        Image.Image.save(self.frames[0], name, "GIF", duration=self.duration,
                         loop=self.loop,
                         append_images=self.frames[1:],
                         save_all=True)