#include <iostream>
#include <algorithm>
#include <vector>
#include <map>

std::vector<int> getInputDataFromCin() {
    std::vector<int> data;
    int num;
    while (std::cin >> num) {
        data.push_back(num);
    }
    return data;
}

std::map<int, int> getCardinalityMap(std::vector<int> &input) {
    std::map<int, int> cardinality;

    for (int num: input) {
        cardinality[num] = ++cardinality[num];
    }

    return cardinality;
}

std::vector<std::pair<int, int>> getFrequencyExtremes(std::map<int, int> &cardinality, int n = 3, bool highest = true) {
    std::vector<std::pair<int, int>> cardinalityVector(cardinality.begin(), cardinality.end());

    std::partial_sort(cardinalityVector.begin(),
        cardinalityVector.begin() + n, cardinalityVector.end(), [&highest](std::pair<int, int> x, std::pair<int, int> y) {return highest ? (x.second > y.second) : (x.second < y.second); });
    
    std::vector<std::pair<int, int>> res(cardinalityVector.begin(), cardinalityVector.begin() + n);

    return res;
}

int getSolution() {
    std::vector<int> input = getInputDataFromCin();

    std::map<int, int> cardinality = getCardinalityMap(input);

    std::vector<std::pair<int, int>> extremeValues = getFrequencyExtremes(cardinality, 3, false);

    int sol = 1;

    for (auto &p : extremeValues) sol = sol * p.first;

    return sol;
}

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);

    const int solution = getSolution();

    std::cout << solution << std::endl;

    return 0;
}