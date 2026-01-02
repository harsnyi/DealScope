all:
  vars:
    ansible_user: ubuntu
    ansible_ssh_private_key_file: {{ ansible_key }}

  children:
    postgres_group:
      hosts:
        postgres:
          ansible_host: {{ postgres_public_ip }}

    airflow_group:
      hosts:
        airflow:
          ansible_host: {{ airflow_public_ip }}
