"""Version information."""

from importlib.metadata import PackageNotFoundError, version

try:
    __version__ = version("leneda-client")
except PackageNotFoundError:
    # Fallback for editable/local source-tree usage before package metadata exists.
    __version__ = "0.0.0"
