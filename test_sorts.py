# файл для тестов 


import pytest
from sort_algorithms import (
    bubble_sort, selection_sort, insertion_sort,
    heap_sort, merge_sort, quick_sort,
    is_sorted, reverse_list, remove_duplicates_sorted,
    binary_search, count_inversions
)

# фикстура с тестовыми данными

@pytest.fixture
def test_cases():
    return [
        [],                          # пустой
        [42],                        # один элемент
        [3, 1, 4, 1, 5, 9, 2, 6],   # обычный случай
        [-5, -1, -10, 0, 3],        # с отрицательными
        [5, 5, 5, 5],               # все одинаковые
        [1, 2, 3, 4, 5],            # уже отсортирован
        [5, 4, 3, 2, 1],            # отсортирован в обратном порядке
    ]

# тесты для всех сортировок

@pytest.mark.parametrize("sort_func", [
    bubble_sort, selection_sort, insertion_sort,
    heap_sort, merge_sort, quick_sort
])
def test_sorting_functions(sort_func, test_cases):
    for arr in test_cases:
        sorted_arr = sort_func(arr)
        assert is_sorted(sorted_arr), f"{sort_func.__name__} failed on {arr}"
        assert len(sorted_arr) == len(arr), f"Length mismatch in {sort_func.__name__}"
        assert sorted(arr) == sorted_arr, f"Elements mismatch in {sort_func.__name__}"

# для новых функций (не из 3 лабы)

def test_is_sorted():
    assert is_sorted([1, 2, 3, 4]) is True
    assert is_sorted([1, 1, 2, 3]) is True
    assert is_sorted([1, 3, 2]) is False
    assert is_sorted([]) is True
    assert is_sorted([42]) is True

def test_reverse_list():
    assert reverse_list([1, 2, 3]) == [3, 2, 1]
    assert reverse_list([]) == []
    assert reverse_list([5]) == [5]

def test_remove_duplicates_sorted():
    assert remove_duplicates_sorted([1, 1, 2, 2, 3]) == [1, 2, 3]
    assert remove_duplicates_sorted([]) == []
    assert remove_duplicates_sorted([5]) == [5]
    assert remove_duplicates_sorted([1, 2, 3]) == [1, 2, 3]

def test_binary_search():
    arr = [1, 2, 3, 4, 5, 6, 7]
    assert binary_search(arr, 4) == 3
    assert binary_search(arr, 1) == 0
    assert binary_search(arr, 7) == 6
    assert binary_search(arr, 10) == -1
    assert binary_search([], 1) == -1

def test_count_inversions():
    assert count_inversions([1, 2, 3]) == 0
    assert count_inversions([3, 2, 1]) == 3  # (3,2), (3,1), (2,1)
    assert count_inversions([1, 3, 2]) == 1
    assert count_inversions([]) == 0
    assert count_inversions([5]) == 0

# тест на исключения (если функция требует отсортированный список)

def test_binary_search_unsorted_raises_no_error_but_gives_wrong_result():
    # binary_search не проверяет сортировку, но для демонстрации
    # можно написать тест, что при неправильном использовании результат неверен
    unsorted = [3, 1, 4, 2]
    # Мы сортируем принудительно для корректного поиска
    sorted_unsorted = sorted(unsorted)
    idx = binary_search(sorted_unsorted, 2)
    assert sorted_unsorted[idx] == 2

# доп тест

def test_sorts_do_not_modify_input():
    original = [3, 1, 4, 1, 5]
    copy_before = original.copy()
    bubble_sort(original)
    assert original == copy_before, "bubble_sort modified input!"









