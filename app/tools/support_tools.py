from datetime import datetime


def lookup_account_status():

    return {
        "account_id": "ACC123",
        "plan": "Enterprise",
        "status": "Active"
    }


def lookup_subscription():

    return {
        "renewal_date": "2026-12-01",
        "auto_renew": True
    }


def create_support_ticket():

    return {
        "ticket_id": "SUP123",
        "created_at": str(datetime.utcnow())
    }