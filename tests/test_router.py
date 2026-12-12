from cascadeiq.router import route_query
def test_pin_query():
    result=route_query("Please reset my card PIN")
    assert result["intent"]=="card_pin_reset" and not result["escalate"]
def test_unknown_query_escalates():
    assert route_query("Unusual issue with my bank account")["escalate"]
def test_threshold_can_escalate():
    assert route_query("Please reset my card PIN",.99)["escalate"]
