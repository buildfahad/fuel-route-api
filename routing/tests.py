from django.test import SimpleTestCase, TestCase
from rest_framework.test import APIClient
from .locations import norm_city

# Create your tests here.

class norm_city_tests(SimpleTestCase):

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

    
