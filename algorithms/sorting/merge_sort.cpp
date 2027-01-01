#include <iostream>
#include <sstream>
#include <vector>

std::vector<int> merge(const std::vector<int>& left, const std::vector<int>& right) {
    std::vector<int> result;

    size_t i = 0, j = 0;
    size_t l = left.size(), r = right.size();

    while ((i < l) && (j < r)) {
        if (left[i] <= right[j]) {
            result.push_back(left[i]);
            ++i;
        } else {
            result.push_back(right[j]);
            ++j;
        }
    }

    while (i < l) {
        result.push_back(left[i]);
        ++i;
    }

    while (j < r) {
        result.push_back(right[j]);
        ++j;
    }

    return result;
}

std::vector<int> mergeSort(const std::vector<int>& arr,
                           size_t left, size_t right) {
    if (right - left <= 1) {
        return std::vector<int>(
            arr.begin() + left,
            arr.begin() + right
        );
    }

    size_t mid = left + (right - left) / 2;

    std::vector<int> leftArr = mergeSort(arr, left, mid);
    std::vector<int> rightArr = mergeSort(arr, mid, right);

    return merge(leftArr, rightArr);
}

int main(int argc, char* argv[]) {
    if (argc != 2) {
        std::cerr << "Usage: " << argv[0] << " \"3 7 -9 8 0\"\n";
        return 1;
    }

    std::stringstream convertArr{argv[1]};
    std::vector<int> arr;

    int value;
    while (convertArr >> value) {
        arr.push_back(value);
    }

    arr = mergeSort(arr, 0, arr.size());

    std::cout << "Array sorted using merge sort: ";

    for (size_t i = 0; i < arr.size(); ++i) {
        std::cout << arr[i];

        if (i != arr.size() - 1) {
            std::cout << " ";
        }
    }

    std::cout << "\n";

    return 0;
}
