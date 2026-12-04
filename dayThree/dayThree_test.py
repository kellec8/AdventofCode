import pytest
from dayThree import findSquares
from dayThree import findSquaresRot

TEST_CASES = [
    pytest.param(
        "D:/Github Repo/AdventofCode/dayThree/tests/findSquares/test1.txt", 
        1, 
        id="Test Case 1"),
    pytest.param("D:/Github Repo/AdventofCode/dayThree/tests/findSquares/test2.txt", 
        1, 
        id="Test Case 2"),
    pytest.param("D:/Github Repo/AdventofCode/dayThree/tests/findSquares/test3.txt", 
        1, 
        id="Test Case 3"),
    pytest.param("D:/Github Repo/AdventofCode/dayThree/tests/findSquares/test4.txt", 
        1, 
        id="Test Case 4"),
    pytest.param("D:/Github Repo/AdventofCode/dayThree/tests/findSquares/test5.txt",
        2,
        id="Test Case 5"),
    pytest.param("D:/Github Repo/AdventofCode/dayThree/tests/findSquares/test6.txt",
        2,
        id="Test Case 6"),
    pytest.param("D:/Github Repo/AdventofCode/dayThree/tests/findSquares/test7.txt",
        2,
        id="Test Case 7"),
    pytest.param("D:/Github Repo/AdventofCode/dayThree/tests/findSquares/test8.txt",
        2,
        id="Test Case 8"),
    pytest.param("D:/Github Repo/AdventofCode/dayThree/tests/findSquares/test9.txt",
        5,
        id="Test Case 9"),
    pytest.param("D:/Github Repo/AdventofCode/dayThree/tests/findSquares/test10.txt",
        30,
        id="Test Case 10")
]

TEST_CASES_ROT = [
    pytest.param(
        "D:/Github Repo/AdventofCode/dayThree/tests/findSquaresRot/test1.txt",
        1,
        id="Test Case Rot 1"),
    pytest.param(
        "D:/Github Repo/AdventofCode/dayThree/tests/findSquaresRot/test2.txt",
        1,
        id="Test Case Rot 2"),
    pytest.param(
        "D:/Github Repo/AdventofCode/dayThree/tests/findSquaresRot/test3.txt",
        1,
        id="Test Case Rot 3"),
    pytest.param(
        "D:/Github Repo/AdventofCode/dayThree/tests/findSquaresRot/test4.txt",
        1,
        id="Test Case Rot 4"),
    pytest.param(
        "D:/Github Repo/AdventofCode/dayThree/tests/findSquaresRot/test5.txt",
        6,
        id="Test Case Rot 5"),
    pytest.param(
        "D:/Github Repo/AdventofCode/dayThree/tests/findSquaresRot/test6.txt",
        6,
        id="Test Case Rot 6"),
    pytest.param(
        "D:/Github Repo/AdventofCode/dayThree/tests/findSquaresRot/test7.txt",
        5,
        id="Test Case Rot 7"),
    pytest.param(
        "D:/Github Repo/AdventofCode/dayThree/tests/findSquaresRot/test8.txt",
        196,
        id="Test Case Rot 8")
]
@pytest.mark.parametrize("filename, expected", TEST_CASES)
def test_findSquares(filename, expected):
    assert findSquares(filename) == expected

@pytest.mark.parametrize("filename, expected", TEST_CASES_ROT)
def test_findSquaresRot(filename, expected):
    assert findSquaresRot(filename) == expected
    
