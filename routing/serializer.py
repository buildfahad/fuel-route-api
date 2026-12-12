from rest_framework import serializers
from .constants import US_STATES


def parse_city_state(location: str) ->tuple[str, str]:
    format_msg = "Usage: 'CITY, ST' e.g. 'DALLAS, TX'"
    try:
        city, state = location.rsplit(",", 1)
    except ValueError: 
        raise serializers.ValidationError(format_msg)

    city = city.strip().upper()
    state = state.strip().upper()
    if state not in US_STATES:
        raise serializers.ValidationError(format_msg)

    if not city:
        raise serializers.ValidationError(format_msg)

    return (city, state)



class RouteSerializer(serializers.Serializer):
    start = serializers.CharField(max_length=100) 
    finish = serializers.CharField(max_length=100)

    def validate_start(self, start):
        return parse_city_state(start)

    def validate_finish(self, finish):
        return parse_city_state(finish)

    def validate(self, data):
        if data["start"] == data["finish"]:
            raise serializers.ValidationError("START and FINISH cannot be same")
        return data