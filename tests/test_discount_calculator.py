from discount_calculator import calculate_discount

def test_discount_applied():
    """Test that discount is applied when percentage is 20% or higher"""
    assert calculate_discount(100, 20) == 80.0
    assert calculate_discount(100, 25) == 75.0

def test_no_discount_applied():
    """Test that no discount is applied when percentage is below 20%"""
    assert calculate_discount(100, 19) == 100.0
    assert calculate_discount(100, 10) == 100.0

def test_edge_cases():
    """Test edge cases"""
    assert calculate_discount(100, 20) == 80.0  # Exactly 20%
    assert calculate_discount(0, 50) == 0.0     # Zero price