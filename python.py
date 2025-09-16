def analyze_sentence():
    """
    This function reads a sentence character by character until a point is encountered.
    It counts:
    1. Total characters (including the point)
    2. Number of words (separated by single spaces)
    3. Number of vowels (both lowercase and uppercase)
    """
    
    # Initialize counters as required
    total_chars = 0      # Counter for total characters
    word_count = 0       # Counter for words
    vowel_count = 0      # Counter for vowels
    
    # Define what constitutes a vowel
    vowels = "aeiouAEIOU"
    
    # Track if we're currently inside a word
    in_word = False
    
    print("Please enter your sentence character by character.")
    print("Enter a period (.) to finish the sentence.")
    
    # Process characters until we encounter a point
    while True:
        # Get input from user (just the first character if they enter more)
        char_input = input("Enter a character: ")
        char = char_input[0] if char_input else ''  # Take first character if input exists
        
        # Count this character
        total_chars += 1
        
        # Check if it's a vowel
        if char in vowels:
            vowel_count += 1
        
        # Check for word boundaries
        if char == ' ':  # Space indicates word boundary
            if in_word:  # If we were in a word, this space ends it
                word_count += 1
                in_word = False
        elif char == '.':  # Period indicates end of sentence
            if in_word:  # If we were in a word, count it
                word_count += 1
            break  # Exit the loop
        else:  # Regular character (not space or period)
            in_word = True  # We're in a word
    
    # Display results
    print("\n--- Sentence Analysis Results ---")
    print(f"Total characters: {total_chars}")
    print(f"Number of words: {word_count}")
    print(f"Number of vowels: {vowel_count}")

# Run the analysis
analyze_sentence()