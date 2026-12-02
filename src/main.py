from src.analyzer import calculate_entropy, detect_character_pool, analyze_length


def main():
    password = input("Enter a fictional test password: ")

    length = analyze_length(password)
    pool_size = detect_character_pool(password)
    entropy = calculate_entropy(password)

    print("\nPassword Analysis")
    print("----------------")
    print(f"Length: {length}")
    print(f"Character pool size: {pool_size}")
    print(f"Theoretical entropy: {entropy:.2f} bits")


if __name__ == "__main__":
    main()
