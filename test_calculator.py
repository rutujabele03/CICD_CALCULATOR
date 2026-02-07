from calculator import add,subtract,multiply,divide

def test_add():
    assert add(10,2) == 12
    
def test_subtract():
    assert subtract(10,2) == 8
    
def test_multiply():
    assert multiply(10,2) == 20
    
def test_divide():
    assert divide(10,2) == 5