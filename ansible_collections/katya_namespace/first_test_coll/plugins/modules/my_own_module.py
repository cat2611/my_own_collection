#!/usr/bin/python

# Copyright: (c) 2018, Terry Jones <terry.jones@example.org>
# GNU General Public License v3.0+ (see COPYING or https://www.gnu.org/licenses/gpl-3.0.txt)
from __future__ import (absolute_import, division, print_function)
__metaclass__ = type

DOCUMENTATION = r'''
---
module: my_test_create_file

short_description: Создаёт текстовый файл на ВМ

version_added: "1.0.0"

description: Этот модуль создаёт текстовый файл..

options:
    path:
        description: Путь к файлу, который нужно создать.
        required: true
        type: str
    content:
        description: Содержимое, которое нужно записать в файл.
        required: true
        type: str

author:
    - Katya (@yourGitHubHandle)
'''

EXAMPLES = r'''
# Создать файл с содержимым
- name: Создать файл
  my_namespace.my_collection.my_test:
    path: /tmp/hello.txt
    content: "hello world"

# Перезаписать файл другим содержимым
- name: Обновить файл
  my_namespace.my_collection.my_test:
    path: /tmp/hello.txt
    content: "new content"
'''

RETURN = r'''
path:
    description: Путь к созданному файлу.
    type: str
    returned: always
    sample: '/tmp/hello.txt'
content:
    description: Содержимое, записанное в файл.
    type: str
    returned: always
    sample: 'hello world'
changed:
    description: Был ли файл изменён.
    type: bool
    returned: always
    sample: true
'''

import os
from ansible.module_utils.basic import AnsibleModule


def run_module():
    # параметры
    module_args = dict(
        path=dict(type='str', required=True),
        content=dict(type='str', required=True)
    )

    # результат
    result = dict(
        changed=False,
        path='',
        content=''
    )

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

    # проверка на существование файла
    try:
        if os.path.exists(path):
            with open(path, 'r') as f:
                old_content = f.read()
            if old_content == content:
                # файл существует - выход
                module.exit_json(**result)
    except Exception as e:
        module.fail_json(msg='Не удалось прочитать файл: %s' % e, **result)

    # создание папки + проверка
    directory = os.path.dirname(path)
    if directory and not os.path.exists(directory):
        try:
            os.makedirs(directory)
        except Exception as e:
            module.fail_json(msg='Не удалось создать папку: %s' % e, **result)

    # пишем файл
    try:
        with open(path, 'w') as f:
            f.write(content)
        result['changed'] = True
    except Exception as e:
        module.fail_json(msg='Не удалось записать файл: %s' % e, **result)

    module.exit_json(**result)


def main():
    run_module()


if __name__ == '__main__':
    main()
