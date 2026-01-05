cmake_minimum_required(VERSION 3.20)
project(TestProject VERSION 1.0 LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 17)


find_package(Boost 1.82 REQUIRED COMPONENTS filesystem system)  # Find Package beschreibt die genutzten Bibliothekspakete für das Cmake-Projekt (das wichtigste für uns)
find_package(Qt6 6.6 REQUIRED COMPONENTS Core Widgets Gui)
find_package(OpenSSL 3.0 REQUIRED)
find_package(ZLIB 1.3 REQUIRED)
find_package(CURL 8.1 REQUIRED)

add_executable(TestApp 
    src/main.cpp
)

target_link_libraries(TestApp   # target_link_libraries() beschreibt welches target welche genauen bibliotheken benutzt (weniger relevant für uns)
    PRIVATE
        Boost::filesystem
        Boost::system
        Qt6::Core
)
