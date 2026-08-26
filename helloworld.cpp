#include <iostream>
#include <string>
#include "person.hpp"

int main() {
    person you;
    you.getName();

    std::cout<<"Nice to meet you, "<<you.firstname<<" "<<you.lastname<<"!\n";

    return 0;
}