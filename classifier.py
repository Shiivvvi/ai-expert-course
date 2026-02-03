import boto3
import json


def ask_ai(prompt):
    client = boto3.client("bedrock-runtime", region_name="us-east-1")

    response = client.invoke_model(
        modelId="us.anthropic.claude-3-5-sonnet-20241022-v2:0",
        body=json.dumps({
            "anthropic_version": "bedrock-2023-05-31",
            "max_tokens": 200,
            "messages": [
                {"role": "user", "content": prompt}
            ]
        }),
    )

    result = json.loads(response["body"].read())
    return result["content"][0]["text"]


# ---- MAIN CLASSIFIER ----
def classify_document(document_text: str) -> dict:
    text = document_text.lower()

    customs_keywords = [
        "customs", "duty", "import", "export",
        "declaration", "tariff", "entry form"
    ]

    shipping_keywords = [
        "bill of lading", "b/l", "airway bill", "awb",
        "shipment", "shipping", "packing list",
        "delivery note", "consignment"
    ]

    commercial_keywords = [
        "invoice", "commercial invoice",
        "purchase order", "po", "pro forma",
        "quotation", "sales order"
    ]

    compliance_keywords = [
        "certificate", "inspection",
        "license", "licence",
        "certificate of origin", "compliance"
    ]

    if any(k in text for k in customs_keywords):
        return {"category": "CUSTOMS", "confidence": "HIGH", "reasoning": "Matched customs keywords"}

    if any(k in text for k in shipping_keywords):
        return {"category": "SHIPPING", "confidence": "HIGH", "reasoning": "Matched shipping keywords"}

    if any(k in text for k in commercial_keywords):
        return {"category": "COMMERCIAL", "confidence": "HIGH", "reasoning": "Matched commercial keywords"}

    if any(k in text for k in compliance_keywords):
        return {"category": "COMPLIANCE", "confidence": "HIGH", "reasoning": "Matched compliance keywords"}

    return {"category": "OTHER", "confidence": "LOW", "reasoning": "No category match"}


# ---- SAFE WRAPPER REQUIRED BY TEST ----
def classify_document_safe(document_text: str) -> dict:
    try:
        return classify_document(document_text)
    except Exception as e:
        return {
            "category": "OTHER",
            "confidence": "LOW",
            "reasoning": f"Classification error: {str(e)}"
        }
