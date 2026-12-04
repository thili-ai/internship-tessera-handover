"""The two small records everything else passes around."""
from dataclasses import dataclass, field


@dataclass
class Doc:
    path: str            # relative to the corpus root, e.g. "runbooks/error-codes.md"
    text: str            # text extracted from the file
    kind: str            # md | html | pdf | email | code | config | scan | text
    meta: dict = field(default_factory=dict)


@dataclass
class Chunk:
    doc: str             # Doc.path
    start: int           # character offsets into Doc.text; text == doc.text[start:end]
    end: int
    text: str
    id: int = -1         # position in the index, set by Index
