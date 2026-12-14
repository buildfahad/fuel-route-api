from routing.locations import norm_city, load_city_lookup
from routing.models import FuelStation
from django.core.management.base import BaseCommand, CommandError

class Command(BaseCommand):          # Django requires the class to be named Command
    help = "Attach lat/lon to fuel stations from a US cities CSV"

    def add_arguments(self, parser):
        parser.add_argument("cities_csv_path")

    def handle(self, *args, **options):
        path = options["cities_csv_path"]

        lookup = load_city_lookup(path)
        stations = list(FuelStation.objects.all())
        if not stations:
            raise CommandError("No stations found. Run load_stations first.")
        matched = 0
        for s in stations:
            key = (norm_city(s.city), s.state)
            if key in lookup:
                s.lat, s.lon = lookup[key]
                matched += 1
            else:
                s.lat = None
                s.lon = None
        FuelStation.objects.bulk_update(stations, ["lat", "lon"])
        percent = matched / len(stations) * 100
        self.stdout.write(f"matched {matched} / {len(stations)} ({percent:.1f}%)")