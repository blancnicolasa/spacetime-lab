from __future__ import annotations

from pathlib import Path


class ArtifactPaths:
    """Helper for organizing animation output folders."""

    def __init__(self, root: str | Path = "artifacts"):
        self.root = Path(root)

    def animation_dir(self, animation_name: str) -> Path:
        return self.root / animation_name

    def frames_dir(self, animation_name: str) -> Path:
        return self.animation_dir(animation_name) / "frames"

    def video_dir(self, animation_name: str) -> Path:
        return self.animation_dir(animation_name) / "video"

    def ensure_all(self, animation_name: str) -> dict[str, Path]:
        frame_dir = self.frames_dir(animation_name)
        video_dir = self.video_dir(animation_name)
        frame_dir.mkdir(parents=True, exist_ok=True)
        video_dir.mkdir(parents=True, exist_ok=True)
        return {"animation": self.animation_dir(animation_name), "frames": frame_dir, "video": video_dir}


def resolve_artifact_dir(animation_name: str, kind: str = "frames", root: str | Path = "artifacts") -> Path:
    paths = ArtifactPaths(root)
    if kind == "frames":
        return paths.frames_dir(animation_name)
    if kind == "video":
        return paths.video_dir(animation_name)
    if kind == "animation":
        return paths.animation_dir(animation_name)
    raise ValueError(f"Unsupported artifact kind: {kind!r}.")


def ensure_animation_output(animation_name: str, kind: str = "frames", root: str | Path = "artifacts") -> Path:
    paths = ArtifactPaths(root)
    if kind == "frames":
        path = paths.frames_dir(animation_name)
    elif kind == "video":
        path = paths.video_dir(animation_name)
    elif kind == "animation":
        path = paths.animation_dir(animation_name)
    else:
        raise ValueError(f"Unsupported artifact kind: {kind!r}.")
    path.mkdir(parents=True, exist_ok=True)
    return path
