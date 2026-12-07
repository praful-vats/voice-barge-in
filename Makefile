PYTHON ?= python
COMMANDS := setup doctor test simulate-smoke simulate benchmark analyze figures formal-check testbed dashboard paper reproduce
.PHONY: $(COMMANDS)
$(COMMANDS):
	$(PYTHON) scripts/workflow.py $@ $(ARGS)
