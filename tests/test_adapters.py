from scripts.validate_adapters import validate

def test_adapter_contracts_are_valid():
    assert validate() == []
