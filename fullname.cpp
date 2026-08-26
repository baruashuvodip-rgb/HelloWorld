#include<iostream>
#include<string>

int main() {
    std::string firstname;
    std::string lastname;
    std::cout<<"What is your name?: ";
    std::cin>>firstname>>lastname;
    std::cout<<"Hello, "<<firstname<<" "<<lastname<<". Nice to meet you!\n";
    return 0;
}
