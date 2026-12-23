#!/usr/bin/python
from __future__ import (absolute_import, division, print_function)
__metaclass__ = type

DOCUMENTATION = r'''
---
module: my_own_module
short_description: Create a text file on remote host
description:
    - Creates a text file at the given path with the given content.
    - Idempotent: does nothing if the file already exists with the same content.
options:
    path:
        description: Path to the file to create.
        required: true
        type: str
    content:
        description: Content to write into the file.
        required: true
        type: str
author:
    - Your Name (@rooot-root)
'''

EXAMPLES = r'''
- name: Create file with content
  my_own_module:
    path: /tmp/test.txt
    content: "Hello from module"
'''

RETURN = r'''
path:
    description: Path of created file.
    type: str
    returned: always
    sample: /tmp/test.txt
content:
    description: Content written.
    type: str
    returned: always
    sample: "Hello from module"
'''

from ansible.module_utils.basic import AnsibleModule
import os

def run_module():
    module_args = dict(
        path=dict(type='str', required=True),
        content=dict(type='str', required=True)
    )
    result = dict(changed=False, path='', content='')
    module = AnsibleModule(
        argument_spec=module_args,
        supports_check_mode=True
    )

    path = module.params['path']
    content = module.params['content']

    result['path'] = path
    result['content'] = content

    if module.check_mode:
        module.exit_json(**result)

    if os.path.exists(path):
        with open(path, 'r') as f:
            existing = f.read()
        if existing == content:
            module.exit_json(**result)

    with open(path, 'w') as f:
        f.write(content)

    result['changed'] = True
    module.exit_json(**result)

def main():
    run_module()

if __name__ == '__main__':
    main()
