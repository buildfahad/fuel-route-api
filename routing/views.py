from rest_framework.views import APIView
from rest_framework.response import Response
from .serializer import RouteSerializer

RESPONSE = {
    "total_distance_miles": 1425,
    "route_map": {
        "type": "LineString",
        "coordinates": [
            [-87.63, 41.88],   # Chicago
            [-90.20, 38.63],   # St. Louis
            [-95.99, 36.15],   # Tulsa
            [-96.80, 32.78],   # Dallas
        ],
    },
  "fuel_stops": [
    {
      "station_id": 23,
      "name": "WOODSHED OF BIG CABIN",
      "address": "I-44, EXIT 283 & US-69",
      "miles_from_start": 321,
      "miles_from_finish": 1104,
      "city": "Big Cabin",
      "state": "OK",
      "dollars_per_gallon":3.243,
      "gallons_bought": 2,
      "fuel_cost_per_stop": 6.486
    },
    { "station_id": 24,
      "name": "KWIK TRIP #796",
      "address": "I-94, EXIT 143 & US-12 & SR-21",
      "miles_from_start": 589,
      "miles_from_finish": 836,
      "city": "Tomah",
      "state": "WI",
      "dollars_per_gallon": 3.291,
      "gallons_bought": 3,
      "fuel_cost_per_stop": 9.873
    },
    { "station_id": 25,
      "name": "PILOT TRAVEL CENTER #1243",
      "address": "I-8, EXIT 119 & SR-85",
      "miles_from_start": 1085,
      "miles_from_finish": 340,
      "city": "Gila Bend",
      "state": "AZ",
      "dollars_per_gallon": 3.912 ,
      "gallons_bought": 1,
      "fuel_cost_per_stop": 3.912
    }
  ],
  "total_fuel_cost": 20.27
  
}
# Create your views here.
class RouteView(APIView):
    def post(self, request):
        serializer = RouteSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        return Response(RESPONSE)

    