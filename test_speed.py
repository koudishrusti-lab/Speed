import pytest
from speed import calculate_speed
def test_calculate_speed():
    result=calculate_speed(100, 2)
    expected=50
    
    assert result==expected
    
def test_calculate_speed2():
    result=calculate_speed(150, 2)
    expected=75
    
    assert result==expected
    
    