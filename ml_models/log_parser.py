import re

class SimpleLogParser:
    def __init__(self):
        self.log_keys = {}
        self.next_id = 0

    def parse_log(self, log_message: str) -> int:
        template = re.sub(r'\d+', '<NUM>', log_message)
        template = re.sub(r'\b(?:[0-9]{1,3}\.){3}[0-9]{1,3}\b', '<IP>', template)
        
        if template not in self.log_keys:
            self.log_keys[template] = self.next_id
            self.next_id += 1
            
        return self.log_keys[template]