from utils.metrics import rmse, percent_improvement

def test_rmse_zero():
    assert rmse([1,2,3], [1,2,3]) == 0.0

def test_percent_improvement():
    assert percent_improvement(10.0, 5.0) == 50.0
