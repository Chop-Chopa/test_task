class TreeStore:

    def __init__(self, item):
        self.item = item

    def getAll(self):
        return self.item

    def getItem(self, id):
        for item in self.item:
            if item['id'] == id:
                return item

    def getChildren(self, id):
        result = []
        for item in self.item:
            if item['parent'] == id:
                result.append(item)
        return result

    def getAllParents(self, id):
        result = []
        item = self.getItem(id)
        while item and item['parent'] != 'root':
            parent = self.getItem(item['parent'])
            result.append(parent)
            item = parent
        return result


items = [
    {"id": 1, "parent": "root"},
    {"id": 2, "parent": 1, "type": "test"},
    {"id": 3, "parent": 1, "type": "test"},
    {"id": 4, "parent": 2, "type": "test"},
    {"id": 5, "parent": 2, "type": "test"},
    {"id": 6, "parent": 2, "type": "test"},
    {"id": 7, "parent": 4, "type": None},
    {"id": 8, "parent": 4, "type": None}
]
ts = TreeStore(items)
print(ts.getItem(4))