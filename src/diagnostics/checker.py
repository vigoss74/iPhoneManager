import shutil
import subprocess


class Diagnostics:

    def check_program(self, program):
        return shutil.which(program) is not None

    def check_iphone(self):
        try:
            result = subprocess.run(
                ["ideviceinfo"],
                capture_output=True,
                text=True,
                timeout=5,
            )
            return result.returncode == 0
        except Exception:
            return False

    def run(self):

        return {
            "libimobiledevice": self.check_program("ideviceinfo"),
            "ifuse": self.check_program("ifuse"),
            "usbmuxd": self.check_program("usbmuxd"),
            "git": self.check_program("git"),
            "python": self.check_program("python"),
            "iphone": self.check_iphone(),
        }