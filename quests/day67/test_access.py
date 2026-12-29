from quests.day67.access import DOCS, AuditLog, can_read, search


def test_67_1_can_read():
    assert can_read("emma", DOCS[3]) and can_read("noah", DOCS[1])
    assert not can_read("noah", DOCS[0]) and not can_read("stranger", DOCS[1])


def test_67_2_search_respects_permissions():
    assert search("grace", "salary bands budget") == ["d1"], "grace may see d1, not the board notes"
    assert search("noah", "salary bands") == []
    assert search("emma", "vpn outage") == ["d4", "d3"]
    assert search("noah", "vpn outage") == ["d3"]


def test_67_3_audit_log():
    log = AuditLog()
    log.search("emma", "vpn outage")
    log.search("noah", "vpn setup")
    log.search("emma", "vpn guide")
    assert log.entries[0] == {"user": "emma", "query": "vpn outage", "doc_ids": ["d4", "d3"]}
    assert log.who_saw("d3") == ["emma", "noah"]
    assert log.who_saw("d1") == []
    assert "text" not in str(log.entries[0].keys())
