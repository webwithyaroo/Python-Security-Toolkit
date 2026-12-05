from hashlib import file_digest
from pathlib import Path


def hash_file(file: str | Path, algorithm: str = "sha256") -> str:
    file_path = Path(file)
    try:
        with file_path.open("rb") as file_handle:
            return file_digest(file_handle, algorithm).hexdigest()
    except FileNotFoundError as e:
        raise FileNotFoundError(f"File not found: {file_path}") from e
    except ValueError as e:
        raise ValueError(f"Unsupported hash algorithm: {algorithm}") from e
