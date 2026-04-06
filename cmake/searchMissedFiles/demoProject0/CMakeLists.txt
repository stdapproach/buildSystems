cmake_minimum_required(VERSION 3.10)
# !!! DISCLAIMER
# this project has been taken from https://github.com/ttroy50/cmake-examples
# just for demo purposes explaining how to search the file in the folder that missed to
# be added into any CMakeLists.txt
#
# Set the minimum version of CMake that can be used
# To find the cmake version run
# $ cmake --version

# Set the project name
project (hello_headers)

# Create a sources variable with a link to all cpp files to compile
set(SOURCES
    src/Hello.cpp
    src/main.cpp
)

# Add an executable with the above sources
add_executable(hello_headers ${SOURCES})

# Set the directories that should be included in the build command for this target
# when running g++ these will be included as -I/directory/path/
target_include_directories(hello_headers
    PRIVATE 
        ${PROJECT_SOURCE_DIR}/include
)
