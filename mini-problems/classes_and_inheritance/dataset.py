class Dataset:
    def __init__(self, name):
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Dataset name must be a non-empty string.")
        self.name = name
        self.observation = []

    def add_observation(self, value):
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise TypeError("Observation must be a number.")
        self.observation.append(value)

    def calculate_mean(self):
        if len(self.observation) == 0:
            return None
        else:
            mean = sum(self.observation) / len(self.observation)
            return mean

    def get_count(self):
        return len(self.observation)

dataset = Dataset("Daily Returns")

dataset.add_observation(0.02)
dataset.add_observation(0.04)
dataset.add_observation(0.06)

print(dataset.calculate_mean())
print(dataset.get_count())