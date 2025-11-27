from arrays import process_scores

def test_process_scores():
    numbers = [10, 20, 30, 40]

    total, average, maximum, minimum = process_scores(numbers)

    assert total == 100
    assert average == 25
    assert maximum == 40
    assert minimum == 10
