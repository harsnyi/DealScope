ANSIBLE        := ansible-playbook
INVENTORY      := inventory.yaml

.PHONY: help ping postgres airflow all check syntax lint

help:
	@echo "Available commands:"
	@echo "  make ping        - Ping all hosts"
	@echo "  make postgres    - Setup Postgres VM"
	@echo "  make airflow     - Setup Airflow VM"
	@echo "  make all         - Run all playbooks"
	@echo "  make check       - Dry-run (check mode)"
	@echo "  make syntax      - Syntax check playbooks"

ping:
	ansible all -i $(INVENTORY) -m ping

postgres:
	$(ANSIBLE) -i $(INVENTORY) playbooks/postgres.yaml

airflow:
	$(ANSIBLE) -i $(INVENTORY) playbooks/airflow.yaml

all:
	$(ANSIBLE) -i $(INVENTORY) playbooks/postgres.yaml
	$(ANSIBLE) -i $(INVENTORY) playbooks/airflow.yaml

check:
	$(ANSIBLE) -i $(INVENTORY) playbooks/postgres.yaml --check
	$(ANSIBLE) -i $(INVENTORY) playbooks/airflow.yaml --check

syntax:
	$(ANSIBLE) --syntax-check playbooks/postgres.yaml
	$(ANSIBLE) --syntax-check playbooks/airflow.yaml
