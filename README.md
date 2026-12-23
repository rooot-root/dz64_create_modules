# my_own_namespace.yandex_cloud_elk

Custom Ansible collection containing the `my_own_module` module and the `my_own_role` role.

## Modules

### my_own_module

Creates a text file on the remote host at the given `path` with the given `content`.
Idempotent: if the file already exists with the same content, no changes are made.

Parameters:
- `path` (required, str): Path to the file to create.
- `content` (required, str): Content to write into the file.

Example:

    - name: Create file with content
      my_own_namespace.yandex_cloud_elk.my_own_module:
        path: /tmp/test.txt
        content: "Hello from module"

## Roles

### my_own_role

Uses `my_own_module` to create a file. All parameters have defaults in `defaults/main.yml`.

Defaults:
- `my_own_module_path`: `/tmp/default_path.txt`
- `my_own_module_content`: `Default content`

Example:

    - name: Use my_own_role
      hosts: localhost
      connection: local
      roles:
        - my_own_namespace.yandex_cloud_elk.my_own_role

## Installation

    ansible-galaxy collection install my_own_namespace-yandex_cloud_elk-1.0.0.tar.gz
