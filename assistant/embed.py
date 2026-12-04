"""Turn text into vectors. Two embedders with the same interface: a real one and a tiny offline one for tests."""
import hashlib
import re

import numpy as np

DEFAULT_MODEL = "sentence-transformers/all-MiniLM-L6-v2"      # 384 dimensions, ~90 MB, runs on a laptop CPU


class SentenceEmbedder:
    """Wraps sentence-transformers. The model downloads on first use. Vectors are unit length, so dot product = cosine."""

    def __init__(self, model_name=DEFAULT_MODEL):
        from sentence_transformers import SentenceTransformer     # imported here so `import thilirag` stays light
        self.name = model_name
        self.model = SentenceTransformer(model_name)

    def embed(self, texts, batch_size=32) -> np.ndarray:
        v = self.model.encode(list(texts), batch_size=batch_size, normalize_embeddings=True, show_progress_bar=False)
        return np.asarray(v, dtype=np.float32)


class HashEmbedder:
    """Offline stand-in: hashes words into a fixed-size bag-of-words vector. No model, no network. Used by the tests."""

    def __init__(self, dim=512):
        self.name, self.dim = f"hash-{dim}", dim

    def embed(self, texts, batch_size=0) -> np.ndarray:
        out = np.zeros((len(texts), self.dim), dtype=np.float32)
        for i, t in enumerate(texts):
            for w in re.findall(r"\w+", t.lower()):
                out[i, int(hashlib.md5(w.encode()).hexdigest(), 16) % self.dim] += 1.0
        n = np.linalg.norm(out, axis=1, keepdims=True)
        return out / np.where(n == 0, 1, n)
