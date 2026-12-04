class GameSettings:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.map_size = 20
            cls._instance.turn = 1
        return cls._instance

    @classmethod
    def get_instance(cls):
        return cls()

    def next_turn(self):
        self.turn += 1
