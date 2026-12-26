class GIFError(Exception):
    """Base error class for libgif."""
    pass

class InvalidFrameType(GIFError):
    """Frames are of invalid type."""
    ...