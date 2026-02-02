class Driver:
    def __init__(self, driver_id, name, license_no, status="ACTIVE"):
        self.driver_id = driver_id
        self.name = name
        self.license_no = license_no
        self.status = status

    def __str__(self):
        return f"{self.driver_id} | {self.name} | {self.license_no} | {self.status}"
