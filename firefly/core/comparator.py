# comparator.py

from typing import Dict, List, Any


def compare_dicts(
    cloud: Dict[str, Any],
    iac: Dict[str, Any],
    parent_key: str = ""
) -> List[Dict[str, Any]]:
    """
    Recursively compare two dictionaries and return list of differences.
    """

    changes: List[Dict[str, Any]] = []

    for key, cloud_value in cloud.items():

        full_key = f"{parent_key}.{key}" if parent_key else key
        iac_value = iac.get(key)

        # If both are dictionaries → recursive comparison
        if isinstance(cloud_value, dict) and isinstance(iac_value, dict):
            changes.extend(compare_dicts(cloud_value, iac_value, full_key))

        # If values differ → record change
        elif cloud_value != iac_value:
            changes.append({
                "KeyName": full_key,
                "CloudValue": cloud_value,
                "IacValue": iac_value
            })

    return changes