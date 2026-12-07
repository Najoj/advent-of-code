#include <algorithm>
#include <fstream>
#include <iostream>
#include <string>
#include <unordered_map>
#include <vector>

int distance(auto start, auto data) {
        int dist = 0;
        for 
        return dist;
}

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


    std::cout << "Part 1: " << distance(0, data) << '\n';
    std::cout << "Part 2: " << distance(0, rearranged_data) << '\n';
}
