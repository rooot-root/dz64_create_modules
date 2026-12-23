# Домашнее задание к занятию «Создание собственных модулей» Кошелев Дмитрий



### РЕШЕНИЕ:
Пользовательская коллекция Ansible, содержащая модуль `my_own_module` и роль `my_own_role`.

## Модули

### my_own_module

Создаёт текстовый файл на удалённом хосте по пути, заданному в параметре `path`, с содержимым, заданным в параметре `content`.
Идемпотентен: если файл уже существует с тем же содержимым, изменения не вносятся.

Параметры:
- `path` (обязательный, str): Путь к создаваемому файлу.
- `content` (обязательный, str): Содержимое, записываемое в файл.

Пример:

    - name: Создать файл с содержимым
      my_own_namespace.yandex_cloud_elk.my_own_module:
        path: /tmp/test.txt
        content: "Привет из модуля"

## Роли

### my_own_role

Использует `my_own_module` для создания файла. Все параметры имеют значения по умолчанию в `defaults/main.yml`.

Значения по умолчанию:
- `my_own_module_path`: `/tmp/default_path.txt`
- `my_own_module_content`: `Default content`

Пример:

    - name: Использовать my_own_role
      hosts: localhost
      connection: local
      roles:
        - my_own_namespace.yandex_cloud_elk.my_own_role

## Установка

    ansible-galaxy collection install my_own_namespace-yandex_cloud_elk-1.0.0.tar.gz
	
	
#
![Задание 1](./img/1.png);
![Задание 1](./img/2.png);
![Задание 1](./img/3.png);
![Задание 1](./img/4.png);
![Задание 1](./img/5.png);

