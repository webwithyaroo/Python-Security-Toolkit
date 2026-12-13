import hashlib
from pathlib import Path

SUPPORTED_ALGORITHMS = {
    "sha256",
    "sha512",
    "blake2b",
    "md5",
}


def hash_file(file: str | Path, algorithm: str = "sha256") -> str:
    file_path = Path(file)
    algorithm = algorithm.lower().strip()

    if algorithm not in SUPPORTED_ALGORITHMS:
        raise ValueError(
            f"Unsupported hash algorithm: {algorithm}. "
            f"Supported algorithms: {', '.join(sorted(SUPPORTED_ALGORITHMS))}"
        )

    if algorithm == "md5":
        import warnings

        warnings.warn(
            "MD5 is cryptographically broken and should not be "
            "used for security-sensitive integrity verification.",
            UserWarning,
            stacklevel=2,
        )

    try:
        with file_path.open("rb") as file_handle:
            return hashlib.file_digest(file_handle, algorithm).hexdigest()

    except FileNotFoundError as error:
        raise FileNotFoundError(f"File not found: {file_path}") from error

    except PermissionError as error:
        raise PermissionError(f"Permission denied: {file_path}") from error

    except IsADirectoryError as error:
        raise IsADirectoryError(
            f"Expected a file, received a directory: {file_path}"
        ) from error
