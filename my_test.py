from max_even_squared import max_even_squared   #import the function to be tested

def test_regular_case():                                
    assert max_even_squared([1, 2, 3, 4]) == 16            

def test_no_even_numbers():
    try:
        max_even_squared([1, 3, 5])
        assert False, "Expected an exception but none was raised"
    except ValueError as e:
        assert "no even numbers found" in str(e)

# complete the following test methods
def test_not_a_list():
    assert max_even_squared("not a list") == "Input must be a list"

def test_non_integer_in_list():
    assert max_even_squared([1, 2.5, 3]) == "All elements in the list must be integers"

def test_empty_list():
    assert max_even_squared([]) == "Input must be a list with at least one element"
