# Ansible Collection - katya_namespace.first_test_coll

Documentation for the collection.
# Ansible Collection: katya_namespace.first_test_coll

Коллекция для создания текстовых файлов на удалённых хостах.

## Содержимое коллекции

- **Модуль `my_own_module`** — создаёт текстовый файл по указанному пути с указанным содержимым.
- **Роль `create_file`** — обёртка над модулем `my_test` с параметрами по умолчанию.

## Требования

- Ansible 2.9 или выше.

## Установка

Скопируйте коллекцию в каталог `ansible_collections/katya_namespace/first_test_coll`
или укажите путь через `ANSIBLE_COLLECTIONS_PATH`.

## Использование модуля

```yaml
- name: Создать файл
  katya_namespace.first_test_coll.my_own_module:
    path: /tmp/hello.txt
    content: "hello world"


