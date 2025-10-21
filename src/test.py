from models.runner import Runner
from parse_config import CONFIG

if __name__ == "__main__":
    Runner(CONFIG).cmdloop()
