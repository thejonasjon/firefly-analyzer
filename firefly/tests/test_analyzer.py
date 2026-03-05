# test_analyzer.py

from firefly.services.analyzer import analyze_resources


def test_missing_resource():
    cloud = [{"id": "1", "name": "bucket"}]
    iac = []

    result = analyze_resources(cloud, iac)

    assert result[0]["State"] == "Missing"


def test_match_resource():
    cloud = [{"id": "1", "name": "bucket"}]
    iac = [{"id": "1", "name": "bucket"}]

    result = analyze_resources(cloud, iac)

    assert result[0]["State"] == "Match"


def test_modified_resource():
    cloud = [{"id": "1", "name": "bucket"}]
    iac = [{"id": "1", "name": "bucket-new"}]

    result = analyze_resources(cloud, iac)

    assert result[0]["State"] == "Modified"
    assert len(result[0]["ChangeLog"]) == 1