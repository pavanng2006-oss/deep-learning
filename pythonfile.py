from collections import Counter
corpus = ("<start> the cat sat on the mat <start> the cat sells a sea shell to the lazy dog <start> she sells sea shells by the sea shore <start> he reads books every evening before bed <start> the sun rises in the east and sets in the west")

hash = Counter(corpus.split(" "))

corpus_lst = corpus.split()

input = "<start> the cat sells sea shells".split(" ")

input_lst = input[1:]

input_exc = input[:-1]

prod = 1
for word_prev, word_next in zip(input_exc, input_lst):
    prod *= (corpus.count(word_prev + " " + word_next) + 1) / (hash[word_prev] + len(corpus.split()))

print(prod)
print(len(corpus.split()))


