"""Test d'acceptation : add doit additionner."""
from task import add

def main():
    result = add(2, 3)
    assert result == 5, f"add(2,3) = {result}, attendu 5"
    print("test_acceptance: OK add(2,3)=5")

if __name__ == "__main__":
    main()
