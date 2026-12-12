import re
KEYWORDS = {
 "card_pin_reset":["pin","passcode"], "card_block":["stolen","lost card","block my card"],
 "fraud_report":["fraud","unauthorized","not mine"], "account_balance":["balance","how much money"],
 "refund_status":["refund","money back"], "loan_payment":["loan payment","emi"],
 "password_reset":["password","login","sign in"], "cash_withdrawal":["atm","cash withdrawal"],
 "chargeback":["chargeback","dispute a card payment"], "statement":["bank statement","statement"],
 "foreign_transaction":["foreign transaction","overseas purchase"],
}
def normalize(value):
    return re.sub(r"[^a-z0-9 ]"," ",value.lower()).strip()
def classify(query):
    clean=normalize(query)
    for intent, terms in KEYWORDS.items():
        if any(term in clean for term in terms):
            return intent, 0.91
    return "other", 0.42
def route_query(query, threshold=0.78):
    intent, confidence=classify(query)
    escalate=confidence < threshold or intent=="other"
    return {"intent":intent,"confidence":confidence,
            "route":"qwen_escalation" if escalate else "intent_handler",
            "escalate":escalate,"reason":"low confidence" if escalate else "intent matched"}
