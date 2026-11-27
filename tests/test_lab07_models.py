import pytest

from models import BiologicalSample, DNASequence, SampleCollection


def sample(sid="S01", group="case"):
    return BiologicalSample(sid, group, DNASequence(sid, "ATGC"))


def test_results_are_a_copy():
    s = sample()
    s.add_result("qc", "pass")
    s.results["qc"] = "hacked"
    assert s.to_dict()["qc"] == "pass"


def test_empty_collection_boundary():
    c = SampleCollection()
    assert len(c) == 0
    assert list(c) == []
    assert c.by_group("case") == []
    assert c.summary() == {}


def test_collection_rejects_duplicates():
    c = SampleCollection()
    c.add(sample("S01"))
    with pytest.raises(ValueError):
        c.add(sample("S01"))

