class AttrDict(dict):
    """
    Справочник атрибутов

    От обычного справочника отличается тем, что значение по ключу dict[key] эквивалентно dict.key

    Для добавления собственных атрибутов класса (self_attributes) есть метод add_self_attributes
    """

    def __init__(self, **kwargs):
        super().__init__()
        self.update(kwargs)

    def add_self_attributes(self, **new_self_attributes):
        for key, value in new_self_attributes.items():
            super().__setattr__(key, value)

    @property
    def self_attributes(self) -> dict:
        """
        Список собственных атрибутов (не входит в словарь и не де/сериализуется)
        """
        return self.__dict__

    def __getattr__(self, key):  # self.key
        if key in self.keys():  # если ключ среди атрибутов,
            return super().__getitem__(key)  # то возвращаем значение атрибут,
        elif key in self.self_attributes:
            return getattr(self, key)
        else:
            return None

    def __getitem__(self, key):  # self[key]
        return self.__getattr__(key)

    def __setattr__(self, key, value):
        """Устанавливает атрибут или элемент словаря.

        Если ключ является собственным атрибутом класса (self_attributes)
        или начинается с подчёркивания — пишем через __setattr__,
        иначе — через __setitem__ (в словарь).

        Пустой ключ '' безопасно уходит в ветку словаря, без падения
        на key[0].
        """
        if key in self.self_attributes or (key and key[0] == '_'):
            super().__setattr__(key, value)
        else:
            super().__setitem__(key, value)

    def __setitem__(self, key, value):  # self[key] = _value
        self.__setattr__(key, value)
