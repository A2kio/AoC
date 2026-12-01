CXX = g++
CXXFLAGS = -Wall -Wextra -std=c++17

SRC_DIR ?= .
OUT_DIR = $(SRC_DIR)/compiled
SOURCES = $(shell find $(SRC_DIR) -type f -name '*.cpp')
TARGET = $(OUT_DIR)/program

all: $(TARGET)

$(TARGET): $(SOURCES)
	mkdir -p $(OUT_DIR)
	$(CXX) $(CXXFLAGS) $(SOURCES) -o $(TARGET)

clean:
	rm -rf $(SRC_DIR)/compiled/$(TARGET)

.PHONY: all clean
