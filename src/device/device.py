import subprocess


class Device:
    def __init__(self):
        self.info = {}

    def refresh(self):
        self.info = {}

        try:
            result = subprocess.run(
                ["ideviceinfo"],
                capture_output=True,
                text=True,
                timeout=5,
            )

            if result.returncode != 0:
                return False

            for line in result.stdout.splitlines():
                if ":" not in line:
                    continue

                key, value = line.split(":", 1)
                self.info[key.strip()] = value.strip()

            return True

        except Exception:
            return False

    def get(self, key, default=""):
        return self.info.get(key, default)

    def connected(self):
        return len(self.info) > 0