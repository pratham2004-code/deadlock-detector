import threading

class ResourceManager:
    def __init__(self, num_resources):
        self.lock = threading.Lock()
        self.resources = [1] * num_resources

    def request_resource(self, resource_id):
        with self.lock:
            if self.resources[resource_id] == 1:
                self.resources[resource_id] = 0
                return True
            return False

    def release_resource(self, resource_id):
        with self.lock:
            self.resources[resource_id] = 1
