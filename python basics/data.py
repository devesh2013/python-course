class DailyDataHelper:
    def __init__(self, items=None):
        self.items = items if items is not None else ["water", "study", "sleep"]
    def search(self, target):
        for index, item in enumerate(self.items, start=1):
            if target.lower() in item.lower():
                print(f"Found '{target}' at #{index}: {item}")
                return
        print(f"'{target}' not found.")
    def __del__(self):
        print("DailyDataHelper closed.")
helper = DailyDataHelper()
helper.search("study")
del helper