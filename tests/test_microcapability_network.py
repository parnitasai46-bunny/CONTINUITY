from intelligence.microcapability_network import (
    build_microcapability_network
)


def test_microcapability_network():

    unmet_need = "Replacement equipment component unavailable"

    capabilities = [
        {
            "capability": "Alternative functioning facility",
            "record_id": "FAC001",
            "source": "Facility report"
        },
        {
            "capability": "Shared spare resource inventory",
            "record_id": "INV002",
            "source": "Inventory system"
        }
    ]

    network = build_microcapability_network(
        unmet_need,
        capabilities
    )

    assert len(network["nodes"]) == 3
    assert len(network["connections"]) == 2

    assert network["nodes"][0]["type"] == "unmet_need"

    for connection in network["connections"]:
        assert connection["from"] == "UNMET_NEED"
        assert connection["verification_required"] is True

    print("MicroCapability Network test passed!")

    print("\nNetwork nodes:")

    for node in network["nodes"]:
        print(node)

    print("\nNetwork connections:")

    for connection in network["connections"]:
        print(connection)


if __name__ == "__main__":
    test_microcapability_network()