from observer_pattern import EventEmitter
ee = EventEmitter()
log = []
ee.on("test", lambda x: log.append(x))
ee.emit("test", 1); ee.emit("test", 2)
assert log == [1, 2]
ee.off("test")
ee.emit("test", 3)
assert log == [1, 2]
once_log = []
ee.once("single", lambda x: once_log.append(x))
ee.emit("single", "a"); ee.emit("single", "b")
assert once_log == ["a"]
assert ee.listener_count("test") == 0
ee.on("x", lambda: None); ee.on("x", lambda: None)
assert ee.listener_count("x") == 2
print("observer_pattern tests passed")
