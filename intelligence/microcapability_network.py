from intelligence.capability_transform import find_transformations


def build_microcapability_network(
    unmet_need,
    discovered_capabilities
):

    transformations = find_transformations(
        unmet_need,
        [
            item["capability"]
            for item in discovered_capabilities
        ]
    )

    evidence_map = {
        item["capability"]: item
        for item in discovered_capabilities
    }

    nodes = [
        {
            "id": "UNMET_NEED",
            "type": "unmet_need",
            "label": unmet_need
        }
    ]

    connections = []

    for index, result in enumerate(transformations):

        evidence = evidence_map[result["capability"]]

        capability_id = f"CAP_{index + 1}"

        nodes.append({
            "id": capability_id,
            "type": "capability",
            "label": result["capability"],
            "source_record": evidence["record_id"],
            "source": evidence["source"]
        })

        connections.append({
            "from": "UNMET_NEED",
            "to": capability_id,
            "proposed_transformation": result["suggestion"],
            "matched_need": result["matched_need"],
            "matched_capability": result["matched_capability"],
            "verification_required": True
        })

    return {
        "nodes": nodes,
        "connections": connections
    }