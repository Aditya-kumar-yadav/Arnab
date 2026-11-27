import os
import sys
import importlib.util

current_dir = os.path.dirname(os.path.abspath(__file__))
backend_dir = os.path.join(current_dir, "backend")

if backend_dir not in sys.path:
    sys.path.insert(0, backend_dir)

os.chdir(backend_dir)

backend_seed_path = os.path.join(backend_dir, "seed.py")
spec = importlib.util.spec_from_file_location("backend_seed", backend_seed_path)
backend_seed = importlib.util.module_from_spec(spec)
sys.modules["backend_seed"] = backend_seed
spec.loader.exec_module(backend_seed)

if __name__ == "__main__":
    backend_seed.seed_database()
