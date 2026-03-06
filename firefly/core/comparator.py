# comparator.py

from typing import Dict, List, Any


def compare_dicts(
    cloud: Dict[str, Any],
    iac: Dict[str, Any],
    parent_key: str = ""
) -> List[Dict[str, Any]]:

    changes: List[Dict[str, Any]] = []

    all_keys = set(cloud.keys()) | set(iac.keys())

    for key in all_keys:

        cloud_value = cloud.get(key)
        iac_value = iac.get(key)

        full_key = f"{parent_key}.{key}" if parent_key else key

        if isinstance(cloud_value, dict) and isinstance(iac_value, dict):
            changes.extend(compare_dicts(cloud_value, iac_value, full_key))

        elif isinstance(cloud_value, list) and isinstance(iac_value, list):

            max_length = max(len(cloud_value), len(iac_value))

            for i in range(max_length):

                array_key = f"{full_key}[{i}]"

                # element exists only in IaC
                if i >= len(cloud_value):
                    changes.append({
                        "KeyName": array_key,
                        "CloudValue": None,
                        "IacValue": iac_value[i]
                    })

                # element exists only in Cloud
                elif i >= len(iac_value):
                    changes.append({
                        "KeyName": array_key,
                        "CloudValue": cloud_value[i],
                        "IacValue": None
                    })

                else:
                    cloud_item = cloud_value[i]
                    iac_item = iac_value[i]

                    # if list contains dictionaries - recurse
                    if isinstance(cloud_item, dict) and isinstance(iac_item, dict):
                        changes.extend(
                            compare_dicts(cloud_item, iac_item, array_key)
                        )

                    # primitive comparison
                    elif cloud_item != iac_item:
                        changes.append({
                            "KeyName": array_key,
                            "CloudValue": cloud_item,
                            "IacValue": iac_item
                        })

        # Primitive value comparison
        elif cloud_value != iac_value:
            changes.append({
                "KeyName": full_key,
                "CloudValue": cloud_value,
                "IacValue": iac_value
            })

    return changes