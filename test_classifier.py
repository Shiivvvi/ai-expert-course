from classifier import classify_document_safe

TEST_DOCUMENTS = [
    {"text": "CUSTOMS DECLARATION Entry...", "expected": "CUSTOMS"},
    {"text": "COMMERCIAL INVOICE INV-001...", "expected": "COMMERCIAL"},
    {"text": "AIRWAY BILL AWB123...", "expected": "SHIPPING"},
    {"text": "CERTIFICATE OF ORIGIN...", "expected": "COMPLIANCE"},
    {"text": "Random memo...", "expected": "OTHER"},
    {"text": "Packing List shipment...", "expected": "SHIPPING"},
    {"text": "Import permit form...", "expected": "CUSTOMS"},
]

def test_classifier():
    passed = 0
    failed = 0

    for test in TEST_DOCUMENTS:
        result = classify_document_safe(test["text"])
        if result["category"] == test["expected"]:
            passed += 1
            print(f"PASS: {test['expected']}")
        else:
            failed += 1
            print(f"FAIL: expected {test['expected']} got {result['category']}")

    print(f"\nResults: {passed}/{passed+failed} passed")

test_classifier()
