import ctypes

lib = ctypes.CDLL("./list.dll")

def initList():
    lib.initList()

def pushBack(value):
    lib.pushBack(value)

def insertAtIndex(index, value):
    return lib.insertAtIndex(index, value)

def removeAtIndex(index):
    return lib.removeAtIndex(index)

def get(index):
    res = ctypes.c_int()
    if lib.getValue(index, ctypes.byref(res)):
        return res.value
    return None

def getSize():
    return lib.getSize()

def clearList():
    lib.clearList()

def to_list():
    return [get(i) for i in range(getSize())]