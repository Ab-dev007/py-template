import pytest

from project.core import add


def test_add():
    assert add(2, 3) == 5


@pytest.mark.gpu
def test_gpu_example():
    """GPU-only example: skipped by `uv run pytest`; on Kaggle run `uv run pytest -m gpu`."""
    torch = pytest.importorskip("torch")
    assert torch.cuda.is_available()
