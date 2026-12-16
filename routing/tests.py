from django.test import SimpleTestCase, TestCase
from rest_framework.test import APIClient
from .locations import norm_city
from rest_framework.exceptions import ValidationError
from .serializer import parse_city_state  

# Create your tests here.

class NormCityTests(SimpleTestCase):

    def test_abbreviation_word_is_replaced(self):
        self.assertEqual(norm_city("SAINT CLOUD"), "STCLOUD")
    def test_abbreviation_replaced_anywhere_in_name(self):
        self.assertEqual(norm_city("EAST SAINT CLOUD"), "EASTSTCLOUD")
    def test_word_containing_abbreviation_is_untouched(self):
        self.assertEqual(norm_city("FORTUNA"), "FORTUNA")

    def test_space_strips(self):
        self.assertEqual(norm_city("MC CALLA"), "MCCALLA")
    
    def test_periods_are_removed(self):
        self.assertEqual(norm_city("ST. CLOUD"), "STCLOUD")
    
    def test_hyphens_are_removed(self):
        self.assertEqual(norm_city("WINSTON-SALEM"), "WINSTONSALEM")

    
class ParseCityStateTests(SimpleTestCase):

    def test_valid_input_returns_uppercase_tuple(self):
        self.assertEqual(parse_city_state("Dallas, TX"), ("DALLAS", "TX"))

    def test_missing_comma_raises(self):
        with self.assertRaises(ValidationError) as ctx:
            parse_city_state("Dallas TX")  
        self.assertIn("Missing comma", str(ctx.exception))


    def test_valid_state_returns_uppercase_tuple(self):
        self.assertEqual(parse_city_state("Dallas, TX"), ("DALLAS", "TX"))

    def test_invalid_state_raises(self):
        with self.assertRaises(ValidationError) as ctx:
            parse_city_state("Dallas, XX")  
        self.assertIn("Unknown state", str(ctx.exception))


    def test_valid_city_returns_uppercase_tuple(self):
        self.assertEqual(parse_city_state("Dallas, TX"), ("DALLAS", "TX"))

    def test_missing_city_raises(self):
        with self.assertRaises(ValidationError) as ctx:
            parse_city_state(", TX")
        self.assertIn("City is missing", str(ctx.exception))




class RouteEndpointTests(TestCase):
    def setUp(self):
        self.client = APIClient()

    def test_valid_input_returns_200(self):
        response = self.client.post("/api/route/", {"start": "Chicago, IL", "finish": "Dallas, TX"}, format="json")
        self.assertEqual(response.status_code, 200)

    def test_empty_body_returns_400(self):
        response = self.client.post("/api/route/", {}, format="json")
        self.assertEqual(response.status_code, 400)
        self.assertIn("start", response.json())
        self.assertIn("finish", response.json())

    def test_same_start_finish_returns_400(self):
        response = self.client.post("/api/route/", {"start": "Chicago, IL", "finish": "Chicago, IL"}, format="json")
        self.assertEqual(response.status_code, 400)
        self.assertIn("non_field_errors", response.json())