def reverse_phrases(phrase):
    """ reverse the phrase word by word"""
    # convert the phrase to a list of words
    word_list = phrase.split()
    # use recursive function to reverse the list
    word_list_reversed = reverse_phrases_recursive(word_list)
    # join the words in the list as a phrase
    return ' '.join(word_list_reversed)

def reverse_phrases_recursive(word_list):
    """ reverse the word order in the word list"""
    # base case
    if len(word_list) < 2:
        return word_list
    else:
        # recursive case
        return reverse_phrases_recursive(word_list[1:]) + word_list[:1]

print(reverse_phrases("hello world"))