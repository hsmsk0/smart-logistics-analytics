# This file will be used to read data from CSV files.
import csv
from models.vehicle import Vehicle
from models.driver import Driver
from models.trip import Trip
import os

print("data_store is running")

BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.dirname(__file__)
    )
)
VEHICLES_PATH = os.path.join(BASE_DIR, "data", "vehicles.csv")
DRIVERS_PATH  = os.path.join(BASE_DIR, "data", 'drivers.csv')
TRIPS_PATH    = os.path.join(BASE_DIR, "data", "trips.csv")






def load_vehicles(file_path):
    with open(file_path, mode="r") as file:


        print("THE FILE WAS SUCCESSFULLY OPENED.")


        reader = csv.DictReader(file)
        for row in reader:
            plate=row["plate"]
            model=row["model"]
            status=row["status"]
            vehicle_id=row["vehicle_id"]
            year = int(row["year"])

            vehicle = Vehicle(
                vehicle_id=vehicle_id,
                plate=plate,
                model=model,
                year=year,
                status=status
            )
            print(vehicle)






def load_drivers(file_path):

    with open(file_path, mode="r", encoding="utf-16") as file:



        print("THE FILE WAS SUCCESSFULLY OPENED.")


        reader = csv.DictReader(file)
        for row in reader:
            name=row["name"]
            license_no=row["license_no"]
            status=row["status"]
            driver_id=row["driver_id"]


            driver = Driver(
                driver_id=driver_id,
                name=name,
                license_no=license_no,
                status=status
            )
            print(driver)






def load_trips(file_path):
    trips = []

    with open(file_path, mode="r") as file:

        print("\nTRIPS DOSYASI ACILDI")

        reader = csv.DictReader(file)
        for row in reader:
            trip = Trip(
                trip_id=row["trip_id"],
                vehicle_id=row["vehicle_id"],
                driver_id=row["driver_id"],
                date=row["date"],
                km=float(row["km"]),
                route_name=row["route_name"]
            )

            trips.append(trip)

    return trips





load_vehicles(VEHICLES_PATH)
load_drivers(DRIVERS_PATH)
trips = load_trips(TRIPS_PATH)



total_km = 0

for trip in trips:
    total_km += trip.km

print("\nTOTAL KM:", total_km)






vehicle_km = {}

for trip in trips:
    vehicle_id = trip.vehicle_id
    vehicle_km[vehicle_id] = vehicle_km.get(vehicle_id, 0) + trip.km

most_active_vehicle = max(vehicle_km, key=vehicle_km.get)

print("EN AKTIF ARAC:", most_active_vehicle)
print("TOPLAM KM:", vehicle_km[most_active_vehicle])




driver_trip_count = {}

for trip in trips:
    driver_id = trip.driver_id
    driver_trip_count[driver_id] = driver_trip_count.get(driver_id, 0) + 1

top_driver = max(driver_trip_count, key=driver_trip_count.get)

print("THE DRIVER WHO MAKES THE MOST TRIPS:", top_driver)
print("NUMBER OF TRIPS:", driver_trip_count[top_driver])
