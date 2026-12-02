import pytest

from project.core import add


def test_add():
    assert add(2, 3) == 5


@pytest.mark.gpu
def test_gpu_example():
    """GPU-only example: skipped by `pixi run test`; on Kaggle run `pixi run test-gpu`."""
    torch = pytest.importorskip("torch")
    assert torch.cuda.is_available()
