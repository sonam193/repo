from purchase import total_amount

def test_purchase1():
    assert total_amount(1000, 2000, 3000, 4000, 500) == 10500

def test_purchase2():
    assert total_amount(500, 500, 500, 500, 500) == 2500