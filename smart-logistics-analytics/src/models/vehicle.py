class Vehicle:
    def __init__(self, vehicle_id, plate, model, year, status="AVAILABLE"):
        self.vehicle_id = vehicle_id
        self.plate = plate
        self.model = model
        self.year = year
        self.status = status

    def __str__(self):
        return f"{self.vehicle_id} | {self.plate} | {self.model} | {self.year} | {self.status}"
