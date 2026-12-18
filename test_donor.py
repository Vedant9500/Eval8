import unittest

from DONOR import check_eligibility, parser_donor

class ParseDonorTests(unittest.TestCase):
    def test_parse_each_value_into_its_type(self):
        donor = parser_donor("Alice,25,60.5,no")
        self.assertEqual(donor["name"],"Alice")
        self.assertIsInstance(donor["age"], int)
        self.assertEqual(donor["age"],25)
        self.assertIsInstance(donor["weight"],float)
        self.assertEqual(donor["weight"],60.5)
        self.assertIs(donor["donated_recently"],False)

    def test_yes_becomes_true_in_any_case(self):
        self.assertIs(parser_donor("Cara,30,70,YES")["donated_recently"],True)

    def test_rejects_answer_that_is_not_yes_or_no(self):
        with self.assertRaises(ValueError):
            parser_donor("Dan,30,70,maybe")

    def test_rejects_wrong_number_of_values(self):
        with self.assertRaises(ValueError):
            parser_donor("Eve,30,70")

    def test_age_that_is_not_a_whole_number(self):
        with self.assertRaises(ValueError):
            parser_donor("Fay, twenty,70,no")

class EligibilityTests(unittest.TestCase):
    def check(self, line):
        return check_eligibility(parser_donor(line))

    def test_healthy_donor_is_eligible(self):
        self.assertEqual(self.check("Alice,25,60.5,no"),"Eligible")

    def test_too_young(self):
        self.assertEqual(self.check("Bob,17,55.0,no"),"Ineligible - age must be 18-65")

    def test_too_old(self):
        self.assertEqual(self.check("Gus,66,80.0,no"), "Ineligible - age must be 18-65")

    def test_age_limits_are_inclusive(self):
        self.assertEqual(self.check("Hal,18,55.0,no"), "Eligible")
        self.assertEqual(self.check("Ida,65,55.0,no"), "Eligible")

    def test_too_light(self):
        self.assertEqual(self.check("Jo,30,49.9,no"),"Ineligible - weight must be at least 50.0KG")

    def test_exactly_50_kg_is_enough(self):
        self.assertEqual(self.check("Kim,30,50.0,no"),"Eligible")

    def test_donated_rescently(self):
        self.assertEqual(self.check("Lee,30,70.0,yes"), "Ineligible - must not have donated in last 90 days")

if __name__ == "__main__":
    unittest.main()