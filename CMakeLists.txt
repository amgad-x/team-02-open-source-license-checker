cmake_minimum_required(VERSION 3.15)
project(DemoApp VERSION 1.0 LANGUAGES CXX)

# Finde externe Bibliotheken
find_package(Qt6 COMPONENTS Widgets REQUIRED)
find_package(Boost REQUIRED COMPONENTS filesystem system)
find_package(OpenSSL REQUIRED)

# Eigene Bibliothek
add_library(MyLib
    src/mylib.cpp
    include/mylib.h
)

target_include_directories(MyLib
    PUBLIC include
)

target_link_libraries(MyLib
    PUBLIC Qt6::Widgets
    PRIVATE OpenSSL::SSL)

# Haupt-Executable
add_executable(DemoApp
    src/main.cpp
)

target_link_libraries(DemoApp
    PRIVATE MyLib
    PRIVATE Boost::filesystem
    PRIVATE Boost::system
    PRIVATE pthread
)

# Optionales Plugin
add_library(PluginA MODULE
    plugins/plugin_a.cpp
)

target_link_libraries(PluginA
    PUBLIC MyLib
    PRIVATE Boost::filesystem
)
