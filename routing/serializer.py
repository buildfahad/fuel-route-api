from rest_framework import serializers
from .constants import US_STATES


def parse_city_state(location: str) ->tuple[str, str]:
    
    try:
        city, state = location.rsplit(",", 1)
    except ValueError: 
        raise serializers.ValidationError('Missing comma. Use "City, ST", e.g. "Dallas, TX".')

    city = city.strip().upper()
    state = state.strip().upper()
    if state not in US_STATES:
        raise serializers.ValidationError('Unknown state code "XX". Use a 2-letter US code, e.g. "TX".')

    if not city:
        raise serializers.ValidationError('City is missing. Use "City, ST", e.g. "Dallas, TX".')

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