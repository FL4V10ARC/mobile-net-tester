CC = gcc
CFLAGS = -Wall -Wextra -std=c11
TARGET = analyzer
SOURCE = analyzer.c

all:
	$(CC) $(CFLAGS) $(SOURCE) -o $(TARGET)

run: all
	cd .. && ./c_analyzer/$(TARGET)

clean:
	rm -f $(TARGET)
