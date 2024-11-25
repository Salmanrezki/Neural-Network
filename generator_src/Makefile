.PHONY: all clean fclean re

NAME ?= my_torch_generator
SRC = generator.py
TARGET = ../$(NAME)

all: $(TARGET)

$(TARGET): $(SRC)
	echo "#!/usr/bin/env python3" > $(TARGET)
	cat $(SRC) >> $(TARGET)
	chmod +x $(TARGET)

clean:
	rm -f $(TARGET)

fclean: clean

re: fclean all
