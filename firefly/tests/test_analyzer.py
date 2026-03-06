# test_analyzer.py

import pytest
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


def test_detect_iac_only_key():
    """
    Ensures IaC-only keys are detected (fix for critical bug).
    """
    cloud = [{"id": "1", "name": "bucket"}]
    iac = [{"id": "1", "name": "bucket", "managed_by": "terraform"}]

    result = analyze_resources(cloud, iac)

    assert result[0]["State"] == "Modified"
    assert result[0]["ChangeLog"][0]["KeyName"] == "managed_by"


def test_detect_cloud_only_key():
    cloud = [{"id": "1", "name": "bucket", "region": "us-east-1"}]
    iac = [{"id": "1", "name": "bucket"}]

    result = analyze_resources(cloud, iac)

    assert result[0]["State"] == "Modified"
    assert result[0]["ChangeLog"][0]["KeyName"] == "region"


def test_nested_property_difference():
    cloud = [{
        "id": "1",
        "config": {"memory": "2GB"}
    }]

    iac = [{
        "id": "1",
        "config": {"memory": "4GB"}
    }]

    result = analyze_resources(cloud, iac)

    assert result[0]["State"] == "Modified"
    assert result[0]["ChangeLog"][0]["KeyName"] == "config.memory"


def test_array_value_difference():
    cloud = [{
        "id": "1",
        "tags": ["prod", "web"]
    }]

    iac = [{
        "id": "1",
        "tags": ["prod", "api"]
    }]

    result = analyze_resources(cloud, iac)

    assert result[0]["State"] == "Modified"
    assert "tags[1]" in result[0]["ChangeLog"][0]["KeyName"]


def test_array_length_mismatch():
    cloud = [{
        "id": "1",
        "ports": [80]
    }]

    iac = [{
        "id": "1",
        "ports": [80, 443]
    }]

    result = analyze_resources(cloud, iac)

    assert result[0]["State"] == "Modified"
    assert result[0]["ChangeLog"][0]["KeyName"] == "ports[1]"


def test_empty_resources():
    cloud = []
    iac = []

    result = analyze_resources(cloud, iac)

    assert result == []


def test_type_mismatch():
    cloud = [{"id": "1", "size": "10"}]
    iac = [{"id": "1", "size": 10}]

    result = analyze_resources(cloud, iac)

    assert result[0]["State"] == "Modified"