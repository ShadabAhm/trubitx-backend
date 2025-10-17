from fastapi import APIRouter, Query

router = APIRouter()

plans_data = {
    "monthly": [
        {
            "name": "Free Trial",
            "price": "$0",
            "duration": "Free for 14 days",
            "description": "Explore TRUBITX with essential features",
            "features": ["1 campaign", "Daily batch updates", "Basic reporting"],
            "buttonText": "Start Free Trial",
            "buttonVariant": "primary",
            "highlighted": False,
        },
        {
            "name": "Pro Plan",
            "price": "$40/month",
            "duration": "",
            "description": "Everything you need to scale",
            "subDescription": "Best for growing teams and multi-market ops.",
            "features": ["Unlimited campaigns", "Advanced reporting", "Multi-market support"],
            "buttonText": "Choose Pro Plan",
            "buttonVariant": "primary",
            "highlighted": False,
        },
        {
            "name": "Enterprise",
            "price": "Custom Pricing",
            "duration": "",
            "description": "Tailored for large organizations",
            "subDescription": "Compliance-ready and mission-critical.",
            "features": ["SLA", "API access", "Dedicated support"],
            "buttonText": "Contact Us",
            "buttonVariant": "outlined",
            "highlighted": True,
            "badge": "Custom Pricing",
        },
    ],
    "annual": [
        {
            "name": "Free Trial",
            "price": "$0",
            "duration": "Free for 14 days",
            "description": "Explore TRUBITX with essential features",
            "features": ["1 campaign", "Daily batch updates", "Basic reporting"],
            "buttonText": "Start Free Trial",
            "buttonVariant": "primary",
            "highlighted": False,
        },
        {
            "name": "Pro Plan",
            "price": "$400/year",
            "duration": "",
            "description": "Everything you need to scale",
            "subDescription": "Best for growing teams and multi-market ops.",
            "features": ["Unlimited campaigns", "Advanced reporting", "Multi-market support", "2 months free"],
            "buttonText": "Choose Pro Plan",
            "buttonVariant": "primary",
            "highlighted": False,
        },
        {
            "name": "Enterprise",
            "price": "Custom Pricing",
            "duration": "",
            "description": "Tailored for large organizations",
            "subDescription": "Compliance-ready and mission-critical.",
            "features": ["SLA", "API access", "Dedicated support"],
            "buttonText": "Contact Us",
            "buttonVariant": "outlined",
            "highlighted": True,
            "badge": "Custom Pricing",
        },
    ],
}

@router.get("/")
def get_plans(billing_cycle: str = Query("monthly", description="Choose between 'monthly' or 'annual'")):
    """
    Get pricing plans based on billing cycle (monthly or annual)
    """
    return {"plans": plans_data.get(billing_cycle, plans_data["monthly"])}
