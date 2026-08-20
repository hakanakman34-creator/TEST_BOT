# Working with text

**Source:** https://buildingai.elementsofai.com/Machine-Learning/working-with-text

---

# III.Working with text

Section exercisesCompletion level

[Exercise 17: Bag of words

Unanswered](#17)[Exercise 18: TF-IDF

Unanswered](#18)

So far we’ve been working with numerical data: when predicting prices of cabins (or "mökki" in Finland) we’ve looked at the size of the cabin, the number of indoor toilets and so on. All of these qualities have been expressible as numbers.

But what if we also had access to textual descriptions of the cabins? For instance, there could be reviews from former tenants: “beautiful lake-side location with lots of nature around!”, or “the cabin is right under a flight path, very noisy!” This may be valuable information, but how can we use it?

Giving text a representation that computers can work with is the foundation of Natural Language Processing (NLP). NLP comprises techniques that enable us to solve various tasks such as internet search, document categorization, and automatic question answering (think of smart assistants such as Siri and Alexa).

By and large, computers are number-crunching machines. So, in order to handle text data, we need to find a way to encode it as numbers. One way to do this is to use the “bag of words” approach, where we just count the number of occurrences of each word in a document.

Below we show a simple example of a bag-of-words matrix where each row describes a line out of a nursery rhyme. Anyone familiar with English language rhymes can probably identify it as the [This Little Piggy](https://en.wikipedia.org/wiki/This_Little_Piggy).

| this | home | way | to | cried | wee | went | all | piggy | stayed | had | none | beef | and | the | roast | market | little |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 |
| 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 1 | 0 | 0 | 1 | 0 | 1 |
| 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 |
| 1 | 1 | 1 | 0 | 1 | 3 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 1 |

The name “bag of words” comes from the fact that the order in which the words are written is not used in any way, and only the words and the number of times they appear matter. It is as if all the words in the sentence are all jumbled together in a big bag so that the order in which they were put into the bag is completely lost. The motivation for ignoring the order of the words is that the number of possible words is already huge and it is challenging enough to learn models that involve thousands of parameters. Models where the occurrence of "this little Piggy" means something else than "Piggy little this" tend to require even more parameters. So we'll start with a simple bag-of-words approach.

You may recall the spam email filter from the [Introduction to AI](https://course.elementsofai.com/) (the first part of the Elements of AI): it was based on the naive Bayes method and involved multiplying likelihood ratios corresponding to the words in the message. You can think of it as a bag-of-words technique because if you do the math in the naive Bayes fashion, the outcome is the same no matter which order the words are given.

A simple example of using the bag-of-words representation would be a similarity comparison, which we could use, for example, in the nearest neighbor method to determine the Manhattan distance between any two lines of text.

## Exercise 17: Bag of words

Beginner

Intermediate

Advanced

Consider the table above that contains the bag-of-word representation of the This Little Piggy nursery rhyme. Compare the lines word by word and add up the differences in the counts of each word. For example the difference (distance) between the first two lines becomes

|1–1| + |0–1| + |0–0| + |1–0| + ... + |1–1| = 0 + 1 + 0 + 1 + ... + 0 = 5

where the |·| marks the absolute value so for example |0–1| = 1.

Which two lines are the most similar to each other?

Select the correct answer

the 1st and the 2nd

the 1st and the 3rd

the 1st and the 4th

the 1st and the 5th

the 2nd and the 3rd

the 2nd and the 4th

the 3rd and the 5th

the 3rd and the 4th

the 4th and the 5th

Submit answer

One problem with the bag-of-words approach is that we are basically placing equal importance on any word: ten occurrences of the word “a” is just as important as ten occurrences of the word “magnificent.” But if we were, for example, considering text sentiment (analyzing how someone feels), “a” and “magnificent” are obviously not equally important.

One popular and effective solution that we can apply to improve on the simple bag-of-words representation is called by the acronym tf-idf.

The technique called by the cumbersome name Term Frequency Inverse Document Frequency (tf-idf) places more weight on occurrences of infrequent words compared to common words like 'a', 'the', 'is', and so on.

In its simplest form the algorithm is as follows:

1. Calculate the frequency (the number of occurrences divided by document length) for each word in your collection of documents. This is the “term frequency”, or  $tf$ . (Note: Ignore punctuation and capitalization when doing this.)
2. Calculate how many documents each word appears in, and divide this by the total number of documents. This is the “document frequency”, or  $df$ . Since we wish to assign less weight to common words, we will use the inverse of this,  $1 \div df$ .
3. There are different ways to combine these two numbers to assign weights to each word. The most common is the product of the term frequency and the logarithm of the inverse of the document frequency:  $tf{-}idf = tf \times log(1 \div df)$ .

This may sound complicated, but don’t panic! It will make more sense with the example below.

Let’s consider these three sentences:

1. "He really, really loves coffee"
2. "My sister dislikes coffee"
3. "My sister loves tea"

In the tf–idf terminology, each of the sentences is a document and collectively they form our corpus. To calculate the tf-idf representation of each document, we start by listing all the unique words we have in the corpus. In this case they are: 'coffee', 'dislikes', 'he', 'loves', 'my', 'really', 'sister', and 'tea'.

Next we look at each document in turn, count the occurrences of each word in it, and divide the number by the length of the document. Remember: frequency is the rate of occurrence, so the number of occurrences divided by the total number of words in a document:

Document 1: he:  $\frac{1}{5}$ , really:  $\frac{2}{5}$ , loves:  $\frac{1}{5}$ , coffee:  $\frac{1}{5}$    
Document 2: my:  $\frac{1}{4}$ , sister:  $\frac{1}{4}$ , dislikes:  $\frac{1}{4}$ , coffee:  $\frac{1}{4}$    
Document 3: my:  $\frac{1}{4}$ , sister:  $\frac{1}{4}$ , loves:  $\frac{1}{4}$ , tea:  $\frac{1}{4}$

Halfway there! Next, let’s calculate the document frequencies of each word. The document frequency of a word is the number of documents that contain at least one occurrence of the word:

coffee:  $\frac{2}{3}$ , dislikes:  $\frac{1}{3}$ , he:  $\frac{1}{3}$ , loves:  $\frac{2}{3}$ , my:  $\frac{2}{3}$ , really:  $\frac{1}{3}$ , sister:  $\frac{2}{3}$ , tea:  $\frac{1}{3}$

Now all there is left is to calculate for each word in each document its tf-idf score by multiplying the term frequency with the logarithm of the inverse of the document frequency.

You should try calculating these numbers by yourself. To get the logarithms, you'll either need a good old fashioned desk calculator with a 'log' key or a spreadsheet application (just type for example '=log(3)' to get the value  $0.4771212547$ ). You can even do the math in many web browsers by simply typing the formula in the search bar.

The base of the logarithm, is not very important, but to get the same numbers as in our examples and exercises, you should use the base-10 logarithm. This seems to be the default in many spreadsheet applications and browsers, but not in desktop calculators or programming languages (such as Python). If you use Python, you can get the base-10 logarithm of `x` by using the function `math.log(x, 10)`.

Take for example the word “he” in Document 1. The term frequency is  $\frac{1}{5}$  since the word appears once, and the document frequency is  $\frac{1}{3}$  since the word appears in one out of the three documents. Summa summarum, the tf-idf value of 'he' in Document 1 is given by  $\frac{1}{5} \times log(\frac{3}{1})$ , which equals approximately  $0.095$ .

Here are all the tf-idf calculations for all the words in the first document:

|  |  |  |  |
| --- | --- | --- | --- |
| he | $tf = \frac{1}{5}$ | $log(\frac{1}{df}) = log(\frac{3}{1})$ | $tf{-}idf = \frac{1}{5} \times log(\frac{3}{1}) = 0.095$ |
| really | $tf = \frac{2}{5}$ | $log(\frac{1}{df}) = log(\frac{3}{1})$ | $tf{-}idf = \frac{2}{5} \times log(\frac{3}{1}) = 0.1908$ |
| loves | $tf = \frac{1}{5}$ | $log(\frac{1}{df}) = log(\frac{3}{2})$ | $tf{-}idf = \frac{1}{5} \times log(\frac{3}{2}) = 0.0352$ |
| coffee | $tf = \frac{1}{5}$ | $log(\frac{1}{df}) = log(\frac{3}{2})$ | $tf{-}idf = \frac{1}{5} \times log(\frac{3}{2}) = 0.0352$ |

The logic behind tf-idf is sound: if a word is very common across all documents (for example “the”, “is”, “a”, “and” etc), it is not very informative when describing a document, even if it appears many times in the document. On the other hand, if a word is very rare in the corpus (“epigenetics”, “gradient”), even a single appearance in a document might be informative.

## Exercise 18: TF-IDF

Beginner

Intermediate

Advanced

Let’s use Humpty Dumpty as our corpus:

```python
Humpty Dumpty sat on a wall,
Humpty Dumpty had a great fall.
All the king's horses and all the king's men
Couldn't put Humpty together again.
```

(Remember, you can type the tf-idf equation into a search engine on your browser to do the calculation)

What is the term frequency for the word “Humpty” in line 1 of Humpty Dumpty?

1

1/6

0.25

What is the term frequency for the word “all” in line 3?

1

2/9

1/9

What is the document frequency for the word “Humpty”?

3/4

3

4/3

What is the tf-idf score for word “Humpty” in line 4 of Humpty Dumpty?

~0.02

~0.22

3/4

Submit answer

After you have obtained a vector representation for your documents, you can utilize them in many different ways. Some classical examples from text classification include detecting the sentiment (positive/negative) of product reviews and the spamminess of an email message (spam/not).

But what use is all of this? Here’s an example to illustrate: for any given sentence in a specific corpus you now have a vector representation. Do you notice the similarity to how we represented cabins in [Chapter 3](http://localhost:3000/Machine-Learning/linear-regression)? For each cabin we had a vector whose components described it in some way. Now for a sentence we have a vector whose components describe the sentence in some way. The point is we can now classify text since it is represented by numbers instead of words.

Another way of obtaining vector representations of documents relies on word embeddings, which are dense real number vector representations of words. We won’t go into detail here on how these are produced here, but curious readers can search for “word2vec”.

Case

## SomeBuddy – support for victims of online harassment

Anything can happen to anyone on social media. In fact, nearly half of social media users have encountered online bullying or harassment online – much of which might actually be a crime. Finnish startup SomeBuddy (Someturva in Finland) provides legal and psychological first aid online in Finnish and Swedish, with the goal of helping anyone in Finland and Sweden who have encountered problematic situations online.

In order to serve people quickly and scalably, the system created by SomeBuddy and Reaktor is based on Natural Language Processing to process people’s answers to an online questionnaire. In a vast majority of cases, the system can tell if a crime has been committed or not and pre-generate information that can be further elaborated on by SomeBuddy’s legal and psychological support team. In this way, machine learning is used to support the work of the knowledgeable and empathetic people at SomeBuddy, who in turn provide support to victims of online harassment.

AI methods used:  
-Natural Language Processing (NLP)  
-Word embeddings  
-Neural network for classification

**Insight from a data scientist**

“Data quality is a key issue. As we worked on this case, we discovered that the model or algorithm we used wasn’t so important in getting accurate results – it was making sure that the data quality was good. That meant we spent a lot of time making sure the way we gather data from people online was done well.

“There are no foolproof guidelines to follow either, a lot is learned by testing. For example, when we started working on this, we decided to lemmatize (a method for simplifying data by grouping words so they can be identified by the dictionary form). However, with the Finnish language, lemmatizing actually made the model’s performance worse.

“We used word embeddings (a method where words are represented by vectors in a vector space) with a lot of success. Facebook’s LASER NLP model was also very helpful for us. LASER combines 93 languages in the same space, which meant the data we had in Finnish was usable for the Swedish language version of the service – it saves us from having to start from scratch every time we expand the service.”

Eija-Leena Koponen, AI Lead at SomeBuddy

[Read more about this case](https://www.reaktor.com/blog/tackling-cyberbullying-with-machine-learning/)