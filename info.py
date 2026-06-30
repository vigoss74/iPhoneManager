import subprocess


class DeviceInfo:

    @staticmethod
    def _run(command):

        try:
            result = subprocess.run(
                command,
                capture_output=True,
                text=True
            )

            return result.stdout

        except Exception:
            return ""

    @staticmethod
    def get():

        raw = DeviceInfo._run(["ideviceinfo"])

        if not raw:
            return {}

        names = {
            "DeviceName": "Имя устройства",
            "ProductType": "Модель",
            "ProductVersion": "Версия iOS",
            "BuildVersion": "Сборка",
            "ModelNumber": "Номер модели",
            "SerialNumber": "Серийный номер",
            "InternationalMobileEquipmentIdentity": "IMEI",
            "InternationalMobileEquipmentIdentity2": "IMEI 2",
            "UniqueDeviceID": "UDID",
            "UniqueChipID": "ECID",
            "HardwareModel": "Аппаратная модель",
            "CPUArchitecture": "Архитектура CPU",
            "RegionInfo": "Регион",
            "ActivationState": "Активация",
            "BasebandVersion": "Модем",
            "BluetoothAddress": "Bluetooth",
            "WiFiAddress": "Wi-Fi",
            "PhoneNumber": "Телефон",
            "TimeZone": "Часовой пояс",
        }

        info = {}

        for line in raw.splitlines():

            if ":" not in line:
                continue

            key, value = line.split(":", 1)

            key = key.strip()
            value = value.strip()

            if key in names and value:
                info[names[key]] = value

        return info
