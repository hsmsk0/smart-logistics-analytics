class FuelRecord:
    def __init__(self, record_id, vehicle_id, date, liters, fuel_type, price_total):
        self.record_id = record_id
        self.vehicle_id = vehicle_id
        self.date = date
        self.liters = liters
        self.fuel_type = fuel_type
        self.price_total = price_total

    def __str__(self):
        return f"{self.record_id} | {self.date} | {self.vehicle_id} | {self.liters}L | {self.price_total} TL"
