class Trip:
    def __init__(self, trip_id, vehicle_id, driver_id, date, km, route_name):
        self.trip_id = trip_id
        self.vehicle_id = vehicle_id
        self.driver_id = driver_id
        self.date = date
        self.km = km
        self.route_name = route_name

    def __str__(self):
        return f"{self.trip_id} | {self.date} | {self.route_name} | {self.km} km"
