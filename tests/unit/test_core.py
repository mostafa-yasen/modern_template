import pytest
from modern_template.core import example_function


@pytest.mark.unit
@pytest.mark.fast
def test_example_function():
    """Test the example_function with sample inputs."""
    assert example_function(2, 3) == 5
    assert example_function(-1, 1) == 0
    assert example_function(0, 0) == 0
