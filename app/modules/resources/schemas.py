from dataclasses import dataclass


@dataclass
class StoredFile:
    path: str
    filename: str
    original_filename: str