#include <algorithm>
#include <fstream>
#include <iostream>
#include <string>
#include <unordered_map>
#include <vector>

int main() {
    const std::string input_file = "data.in";

    std::ifstream file(input_file);
    if (!file) {
        std::cerr << "Could not open " << input_file << '\n';
        return 1;
    }

    std::unordered_map<std::string, int> count;
    std::string line;

    while (std::getline(file, line)) {
        // Match Python's strip() for surrounding whitespace.
        const auto first = line.find_first_not_of(" \t\r\n");
        if (first == std::string::npos) {
            line.clear();
        } else {
            line = line.substr(first, line.find_last_not_of(" \t\r\n") - first + 1);
        }
        ++count[line];
    }

    std::vector<std::pair<std::string, int>> sorted_count(count.begin(), count.end());
    std::sort(sorted_count.begin(), sorted_count.end(),
              [](const auto& a, const auto& b) {
                  return a.second > b.second;
              });

    if (sorted_count.size() < 3) {
        std::cerr << "The file must contain at least three distinct values.\n";
        return 1;
    }

    long long most_common_product = 1;
    for (std::size_t i = 0; i < 3; ++i) {
        most_common_product *= std::stoll(sorted_count[i].first);
    }

    long long least_common_product = 1;
    for (std::size_t i = sorted_count.size() - 3; i < sorted_count.size(); ++i) {
        least_common_product *= std::stoll(sorted_count[i].first);
    }

    std::cout << "Part 1: " << most_common_product << '\n';
    std::cout << "Part 2: " << least_common_product << '\n';
}
