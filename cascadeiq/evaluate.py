from .router import route_query
SAMPLE=[
("Please reset my debit card PIN","card_pin_reset"),
("I think this transaction is fraud","fraud_report"),
("Can I see my current account balance?","account_balance"),
("Where is my refund?","refund_status"),
("I need help with something unusual","other"),
("My card was stolen, block it","card_block"),
("Show me my bank statement","statement"),
("What is the status of my loan EMI?","loan_payment")]
def main():
    correct=0; escalated=0
    for query,expected in SAMPLE:
        result=route_query(query); correct += result["intent"]==expected
        escalated += result["escalate"]
    print(f"Fixture accuracy: {correct/len(SAMPLE):.3f} ({correct}/{len(SAMPLE)})")
    print(f"Escalation rate: {escalated/len(SAMPLE):.3f} ({escalated}/{len(SAMPLE)})")
    print("Synthetic examples only; not a held-out model evaluation.")
if __name__=="__main__": main()
