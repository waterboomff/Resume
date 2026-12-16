"""Offline comparison by asset tag. Both inputs are synthetic."""

def compare(expected, observed):
    for tag in sorted(expected.keys() | observed.keys()):
        if tag not in expected:
            yield f"{tag} | отсутствует в эталоне"
        elif tag not in observed:
            yield f"{tag} | отсутствует в инвентаризации"
        elif expected[tag] != observed[tag]:
            yield f"{tag} | ожидался {expected[tag]}, обнаружен {observed[tag]}"


if __name__ == "__main__":
    netbox = {"PC-01": "192.0.2.1", "PC-02": "192.0.2.2", "PC-03": "192.0.2.3"}
    glpi = {"PC-01": "192.0.2.1", "PC-02": "192.0.2.22", "PC-04": "192.0.2.4"}
    for line in compare(netbox, glpi):
        print(line)
