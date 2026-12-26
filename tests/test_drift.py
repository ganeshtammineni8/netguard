from netguard.drift import find_drift

APPROVED = """hostname sw-test-01
vlan 10
line vty 0 4
 transport input ssh
"""


def test_no_change_gives_empty_list():
    assert find_drift(APPROVED, APPROVED) == []


def test_new_line_is_found():
    current = APPROVED + "vlan 40\n"
    assert find_drift(APPROVED, current) == ["+ vlan 40"]


def test_removed_line_is_found():
    current = APPROVED.replace("vlan 10\n", "")
    assert find_drift(APPROVED, current) == ["- vlan 10"]
