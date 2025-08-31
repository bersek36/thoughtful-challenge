import pytest
from sort_function import sort, validate_inputs, get_volume


class TestValidateInputs:
    """Test cases for the validate_inputs function"""

    def test_valid_positive_numbers(self):
        """Test validation with valid positive numbers"""
        assert validate_inputs([1, 2.5, 10, 100]) == True
        assert validate_inputs([0.1, 1.0, 15.5]) == True

    def test_zero_values(self):
        """Test validation fails with zero values"""
        assert validate_inputs([0, 5, 10]) == False
        assert validate_inputs([5, 0.0, 10]) == False

    def test_negative_values(self):
        """Test validation fails with negative values"""
        assert validate_inputs([-1, 5, 10]) == False
        assert validate_inputs([5, -2.5, 10]) == False

    def test_invalid_data_types(self):
        """Test validation fails with invalid data types"""
        assert validate_inputs(["5", 10, 15]) == False
        assert validate_inputs([5, None, 15]) == False
        assert validate_inputs([5, 10, [15]]) == False

    def test_empty_list(self):
        """Test validation with empty list"""
        assert validate_inputs([]) == False

    def test_mixed_int_float(self):
        """Test validation with mixed int and float values"""
        assert validate_inputs([1, 2.5, 3, 4.0]) == True


class TestGetVolume:
    """Test cases for the get_volume function"""

    def test_integer_dimensions(self):
        """Test volume calculation with integer dimensions"""
        assert get_volume(10, 20, 30) == 6000
        assert get_volume(5, 5, 5) == 125

    def test_float_dimensions(self):
        """Test volume calculation with float dimensions"""
        assert get_volume(10.5, 20.0, 30.5) == 6405.0
        assert get_volume(1.5, 2.5, 3.5) == 13.125

    def test_mixed_dimensions(self):
        """Test volume calculation with mixed int/float dimensions"""
        assert get_volume(10, 20.5, 30) == 6150.0

    def test_small_dimensions(self):
        """Test volume calculation with small dimensions"""
        assert get_volume(0.1, 0.2, 0.3) == 0.006000000000000001


class TestPackageSorting:
    """Test cases for the main sort function covering all possible configurations"""

    # STANDARD packages (not bulky and not heavy)
    def test_standard_small_package(self):
        """Test small standard package"""
        # Small dimensions, light weight
        assert sort(10, 20, 30, 5) == "STANDARD"
        assert sort(50, 50, 50, 10) == "STANDARD"

    def test_standard_edge_cases(self):
        """Test standard packages at edge of thresholds"""
        # Just below bulky volume threshold (999,999 cm³)
        assert sort(99, 99, 101, 19) == "STANDARD"  # Volume: 989,901
        # Just below dimension threshold (149 cm)
        assert sort(149, 10, 10, 19) == "STANDARD"
        # Just below mass threshold (19 kg)
        assert sort(10, 10, 10, 19) == "STANDARD"

    # SPECIAL packages (bulky OR heavy, but not both)
    def test_special_bulky_by_volume_not_heavy(self):
        """Test packages that are bulky by volume but not heavy"""
        # Volume >= 1,000,000 cm³ but mass < 20 kg
        assert sort(100, 100, 100, 15) == "SPECIAL"  # Volume: 1,000,000
        assert sort(200, 100, 50, 19) == "SPECIAL"  # Volume: 1,000,000
        assert sort(110, 110, 110, 10) == "SPECIAL"  # Volume: 1,331,000

    def test_special_bulky_by_dimension_not_heavy(self):
        """Test packages that are bulky by dimension but not heavy"""
        # One dimension >= 150 cm but mass < 20 kg
        assert sort(150, 10, 10, 15) == "SPECIAL"  # Width >= 150
        assert sort(10, 150, 10, 19) == "SPECIAL"  # Height >= 150
        assert sort(10, 10, 150, 5) == "SPECIAL"  # Length >= 150
        assert sort(200, 5, 5, 10) == "SPECIAL"  # Width >> 150

    def test_special_heavy_not_bulky(self):
        """Test packages that are heavy but not bulky"""
        # Mass >= 20 kg but not bulky
        assert sort(50, 50, 50, 20) == "SPECIAL"  # Mass = 20, Volume = 125,000
        assert sort(10, 20, 30, 25) == "SPECIAL"  # Mass > 20, Volume = 6,000
        assert sort(100, 10, 10, 50) == "SPECIAL"  # Mass >> 20, small volume

    # REJECTED packages (both bulky AND heavy)
    def test_rejected_bulky_volume_and_heavy(self):
        """Test packages that are bulky by volume AND heavy"""
        # Volume >= 1,000,000 cm³ AND mass >= 20 kg
        assert (
            sort(100, 100, 100, 20) == "REJECTED"
        )  # Volume: 1,000,000, Mass: 20
        assert (
            sort(200, 100, 50, 25) == "REJECTED"
        )  # Volume: 1,000,000, Mass: 25
        assert sort(150, 150, 150, 50) == "REJECTED"  # Large volume and heavy

    def test_rejected_bulky_dimension_and_heavy(self):
        """Test packages that are bulky by dimension AND heavy"""
        # One dimension >= 150 cm AND mass >= 20 kg
        assert sort(150, 10, 10, 20) == "REJECTED"  # Width >= 150, Mass >= 20
        assert sort(10, 200, 10, 25) == "REJECTED"  # Height >= 150, Mass > 20
        assert sort(10, 10, 300, 50) == "REJECTED"  # Length >> 150, Mass >> 20

    def test_rejected_both_bulky_criteria_and_heavy(self):
        """Test packages that meet both bulky criteria AND are heavy"""
        # Volume >= 1,000,000 AND dimension >= 150 AND mass >= 20
        assert sort(200, 200, 200, 30) == "REJECTED"  # All criteria exceeded
        assert sort(150, 150, 150, 20) == "REJECTED"  # All at thresholds

    # Edge cases at exact thresholds
    def test_threshold_boundaries(self):
        """Test packages at exact threshold boundaries"""
        # Volume exactly at threshold
        assert sort(100, 100, 100, 19) == "SPECIAL"  # Volume = 1M, mass < 20
        assert sort(100, 100, 100, 20) == "REJECTED"  # Volume = 1M, mass = 20

        # Dimension exactly at threshold
        assert sort(150, 10, 10, 19) == "SPECIAL"  # Dim = 150, mass < 20
        assert sort(150, 10, 10, 20) == "REJECTED"  # Dim = 150, mass = 20

        # Mass exactly at threshold
        assert sort(149, 10, 10, 20) == "SPECIAL"  # Not bulky, mass = 20

    # Custom threshold testing
    def test_custom_thresholds(self):
        """Test sort function with custom threshold values"""
        # Custom bulky volume threshold
        assert sort(50, 50, 50, 10, bulky_volume_threshold=100000) == "SPECIAL"

        # Custom dimension threshold
        assert sort(100, 10, 10, 10, bulky_dim_threshold=100) == "SPECIAL"

        # Custom mass threshold
        assert sort(50, 50, 50, 15, mass_threshold=10) == "SPECIAL"

        # Multiple custom thresholds
        assert (
            sort(80, 80, 80, 8, bulky_volume_threshold=500000, mass_threshold=5)
            == "REJECTED"
        )

    # Input validation error cases
    def test_invalid_inputs_raise_exception(self):
        """Test that invalid inputs raise exceptions"""
        with pytest.raises(
            Exception, match="Input parameters must be greater than zero"
        ):
            sort(0, 10, 10, 10)

        with pytest.raises(
            Exception, match="Input parameters must be greater than zero"
        ):
            sort(10, -5, 10, 10)

        with pytest.raises(
            Exception, match="Input parameters must be greater than zero"
        ):
            sort(10, 10, 10, 0)

    # Decimal precision testing
    def test_decimal_precision(self):
        """Test sorting with decimal values"""
        assert (
            sort(99.9, 99.9, 100.1, 19.9) == "STANDARD"
        )  # Just below all thresholds
        assert (
            sort(100.0, 100.0, 100.0, 20.0) == "REJECTED"
        )  # Exactly at thresholds
        assert sort(50.5, 50.5, 79.2, 20.1) == "SPECIAL"  # Heavy but not bulky

    # Extreme values testing
    def test_extreme_values(self):
        """Test sorting with extreme values"""
        # Very large package
        assert sort(1000, 1000, 1000, 100) == "REJECTED"

        # Very small package
        assert sort(0.1, 0.1, 0.1, 0.1) == "STANDARD"

        # Very heavy but small
        assert sort(1, 1, 1, 1000) == "SPECIAL"

        # Very large but light
        assert sort(500, 500, 500, 0.1) == "SPECIAL"


class TestIntegration:
    """Integration tests combining multiple scenarios"""

    def test_realistic_package_scenarios(self):
        """Test with realistic package scenarios"""
        # Small envelope
        assert sort(25, 15, 0.5, 0.1) == "STANDARD"

        # Medium box
        assert sort(40, 30, 20, 5) == "STANDARD"

        # Large TV box (bulky by dimension)
        assert sort(180, 100, 30, 15) == "SPECIAL"

        # Heavy machinery part (heavy but compact)
        assert sort(30, 30, 30, 25) == "SPECIAL"

        # Large appliance (bulky and heavy)
        assert sort(200, 150, 100, 40) == "REJECTED"

        # Furniture piece (bulky by volume)
        assert sort(120, 120, 80, 18) == "SPECIAL"  # Volume: 1,152,000


# Test runner helper
if __name__ == "__main__":
    # Run tests with pytest
    pytest.main(["-v", __file__])
