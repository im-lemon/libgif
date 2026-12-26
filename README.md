# libgif

libgif is a python library for creating gifs with minimal boilerplate.
It works with [pillow](https://github.com/python-pillow/Pillow) to create gifs using images (frames).<br> The API is very easy to work with, using a single public "GIF" class.<br> Here is an example.

```python
from gif import GIF

mygif = GIF(
    frames=[...],
    name=...,
    fps=...,
    loop=...
)

mygif.save()
```

## Install

```bash
pip install libgif
```
```bash
uv pip install libgif
```