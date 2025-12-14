import threading
import time
from src.resource_manager import ResourceManager
from src.deadlock_detector import DeadlockDetector
from src.resolver import DeadlockResolver

resource_manager = ResourceManager(2)
detector = DeadlockDetector()
resolver = DeadlockResolver()

def process(pid, first, second):
    if resource_manager.request_resource(first):
        time.sleep(1)
        if not resource_manager.request_resource(second):
            detector.add_edge(pid, second)

t1 = threading.Thread(target=process, args=("P1", 0, 1))
t2 = threading.Thread(target=process, args=("P2", 1, 0))

t1.start()
t2.start()

time.sleep(2)

if detector.detect_deadlock():
    print("Deadlock detected!")
    print(resolver.resolve("P2"))
