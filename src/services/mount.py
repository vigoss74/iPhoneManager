from pathlib import Path
import subprocess


class MountService:

    MOUNT_POINT = Path("/home/admin/iPhone")

    @classmethod
    def ensure_mountpoint(cls):
        cls.MOUNT_POINT.mkdir(parents=True, exist_ok=True)

    @classmethod
    def is_mounted(cls):
        return cls.MOUNT_POINT.is_dir() and any(cls.MOUNT_POINT.iterdir())

    @classmethod
    def mount(cls):

        cls.ensure_mountpoint()

        result = subprocess.run(
            [
                "ifuse",
                str(cls.MOUNT_POINT),
            ],
            capture_output=True,
            text=True,
        )

        return result.returncode == 0, result.stderr

    @classmethod
    def unmount(cls):

        result = subprocess.run(
            [
                "fusermount",
                "-u",
                str(cls.MOUNT_POINT),
            ],
            capture_output=True,
            text=True,
        )

        return result.returncode == 0, result.stderr

    @classmethod
    def mount_path(cls):
        return str(cls.MOUNT_POINT)