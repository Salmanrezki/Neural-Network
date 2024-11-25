.PHONY: all clean fclean re

BINARIES = my_torch_generator my_torch_analyzer

all: $(BINARIES)

my_torch_generator:
	$(MAKE) -C generator_src

my_torch_analyzer:
	$(MAKE) -C analyzer_src

clean:
	$(MAKE) -C generator_src clean
	$(MAKE) -C analyzer_src clean

fclean: clean
	$(MAKE) -C generator_src fclean
	$(MAKE) -C analyzer_src fclean
	rm -f $(BINARIES)

re: fclean all
