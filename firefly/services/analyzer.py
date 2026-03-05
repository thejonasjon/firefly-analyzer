# analyzer.py

from typing import Dict, List, Any

from firefly.core.comparator import compare_dicts


def build_iac_lookup(
    iac_resources: List[Dict[str, Any]]
) -> Dict[str, Dict[str, Any]]:
    """
    Build hash map for O(1) lookup by id.
    """
    return {
        r["id"]: r
        for r in iac_resources
        if "id" in r
    }


def analyze_resources(
    cloud_resources: List[Dict[str, Any]],
    iac_resources: List[Dict[str, Any]],
) -> List[Dict[str, Any]]:
    """
    Main analyzer function.
    """

    report: List[Dict[str, Any]] = []

    iac_lookup = build_iac_lookup(iac_resources)

    for cloud in cloud_resources:

        resource_id = cloud.get("id")

        if not resource_id:
            raise ValueError("Cloud resource missing 'id' field")

        matching_iac = iac_lookup.get(resource_id)

        if not matching_iac:
            report.append({
                "CloudResourceItem": cloud,
                "IacResourceItem": {},
                "State": "Missing",
                "ChangeLog": []
            })
            continue

        changes = compare_dicts(cloud, matching_iac)

        state = "Match" if not changes else "Modified"

        report.append({
            "CloudResourceItem": cloud,
            "IacResourceItem": matching_iac,
            "State": state,
            "ChangeLog": changes
        })

    return report
