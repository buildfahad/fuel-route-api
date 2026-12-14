import csv
from django.core.management.base import BaseCommand
from routing.constants import US_STATES
from collections import defaultdict
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
from routing.models import FuelStation
from django.db import transaction

class Command(BaseCommand):          # Django requires the class to be named Command
    help = "Load fuel stations from the CSV"

    def add_arguments(self, parser):
        parser.add_argument("csv_path")   # the command takes one argument: the file path

    def handle(self, *args, **options):
        path = options["csv_path"]
        
        with open(path, newline="", encoding="utf-8-sig") as f:
            reader = csv.DictReader(f)
            groups = defaultdict(list)
            total = 0
            dropped = 0
            dropped_codes = set()
            bad_prices = 0

            for row in reader:
                total += 1
                s = row["State"].strip().upper()
                price = row["Retail Price"].strip()
                
                
                try:
                    price = Decimal(price)
                except InvalidOperation:
                    bad_prices += 1
                    continue
                row["Retail Price"] = price
                if s not in US_STATES:
                    dropped_codes.add(s)
                    dropped += 1
                    continue
                groups[row["OPIS Truckstop ID"]].append(row)
            self.stdout.write(f"read {total}, dropped {dropped} non-US states {dropped_codes}, {bad_prices} bad prices, {len(groups)} unique US stations")

            stations = []
            
            for opis_id, rows in groups.items():
                prices = []
                names = []
                
                for r in rows:
                    prices.append(r["Retail Price"])
                    names.append(r["Truckstop Name"].strip())
                avg = sum(prices)/len(prices)
                price = avg.quantize(Decimal("0.001"), rounding=ROUND_HALF_UP)
            
                opis_id = int(opis_id)
                name = max(names, key=len)
                address = rows[0]["Address"].strip()
                city = rows[0]["City"].strip().upper()
                state = rows[0]["State"].strip().upper()
                
                station = FuelStation(opis_id, name, address, city, state, price)
                stations.append(station)
            self.stdout.write(f"{len(stations)} stations built")
            
            with transaction.atomic():
                FuelStation.objects.all().delete()
                created = FuelStation.objects.bulk_create(stations)
                self.stdout.write(f"saved {len(created)} stations")
            


            