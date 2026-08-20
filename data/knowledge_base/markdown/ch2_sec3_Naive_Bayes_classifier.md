# Naive Bayes classifier

**Source:** https://buildingai.elementsofai.com/Dealing-with-Uncertainty/naive-bayes-classifier

---

# III.Naive Bayes classifier

Section exercisesCompletion level

[Exercise 10: Naive Bayes classifier

Unanswered](#10)

One of the most useful applications of the Bayes rule is the so-called Naive Bayes classifier. It is a machine learning technique that can be used to classify objects such as text documents into two or more classes. The classifier is trained by analyzing a set of training data for which the correct classes are given. We cover this in an [Introduction to AI](https://course.elementsofai.com/4/1) and will return to these concepts in this course in [Chapter 4](https://buildingai.elementsofai.com/Neural-Networks). For now, all you need to focus on is that the basic idea is to use the Bayes rule to calculate the probability

```python
 $P(spam \mid words) = P(words \ | \ spam) P(spam) \div P(words)$
```

This is the probability of a message being spam given the words it contains. If this probability is high, then the filter may automatically delete the message or put it into a junk mail folder.

The idea is to use a large collection of spam messages to estimate the frequency of each word in them, which can be used as  $P(words \ | \ spam)$ . The same is done for non-spam messages, which is often called "ham", to estimate  $P(words \ | \ ham)$ . As you may notice, the Bayes rule formula above doesn't really include the latter term, but it is needed to calculate  $P(words)$ , which refers to the word frequencies in all messages (either ham or spam).

Note!

## What do we mean by naive?

![](/illustrations/Chapter-2/2.3_1_Naive-bayes-classifier.svg)

The reason why the Naive Bayes classifier is called 'naive' has to do with processing each word in the message independently and ignoring their order. So according to the Naive Bayes model, a message with the content 'dog bit man' is no different from 'man bit dog'. This way of ignoring the word order is often called a 'bag of words' approach, and we'll return to this issue later in the course.

Processing the words independently leads to a nice procedure where the Bayes rule is applied repeatedly to update the probability each time a new word is received. The procedure is explained in the [Introduction to AI](https://course.elementsofai.com/3/3), so we'll just skip to the resulting algorithm, which is as follows:

1. start with the odds  $1:1$ , which means that the probability of spam is  $0.5$ .
2. calculate the so called likelihood ratio as  $r = P(word \ | \ spam) \div P(word \ | \ ham)$
3. multiply the current odds by  $r$
4. repeat steps 2 and 3 until all words have been processed

**Note**: we are using odds instead of probabilities here because it simplifies the procedure significantly. The relationship between odds and probabilities is explained in the [Introduction to AI](https://course.elementsofai.com/3/1).

To give a simple artificial example, suppose the message is just two words: 'million conferences.' We need the frequencies of the words 'million' and 'conferences' in both spam as well as ham, which can easily be estimated from a collection of both kinds of messages. Let's suppose the frequencies have been estimated as follows:

|  | spam | ham |
| --- | --- | --- |
| million | 0.0016285 | 0.0003198 |
| conferences | 0.0000100 | 0.0000391 |

The ratios calculated in step 2 of the algorithm are then (rounded to four decimal places):

```python
 $P(million \ | \ spam) \div P(million \ | \ ham) = 0.0016285 \div 0.0003198 = 5.0923$
```

```python
 $P(conferences \ | \ spam) \div P(conferences \ | \ ham) = 0.0000100 \div 0.0000391 = 0.2554$
```

When the odds  $1:1$  is multiplied by the first one, it becomes  $5.0923:1$ . This means that given just the word 'million', the probability that the message is spam is about five times as high as the probability that it's ham: the message looks to be spam but may well turn out to be ham after all. With the second word 'conferences', the odds are multiplied by  $0.2554$  so it becomes  $(0.2554 \times 5.0923):1 = 1.30:1$ . Now the chances are almost equal that the message is either spam or ham.

Recall that you can get probability values from odds by using the following simple formula:

```python
 $if \hspace{0.15cm} odds = x:y, then \hspace{0.15cm} probability = x \div (x+y)$
```

For example, the odds  $1.30:1$  makes the probability  $1.30 \div
(1.30 + 1) = 0.565$  (with three decimal places). Or if you think that percentages are nicer,  $56.5 \%$ .

## Exercise 10: Naive Bayes classifier

Beginner

Intermediate

Advanced

We have two dice in our desk drawer. One is a normal, plain dice with six sides. Each of the sides comes up with an equal 1/6 probability. The other one is a loaded dice that also has six sides, but that however gives the outcome six on every second try on average. That means the probability that you get a six is 16.7% with the first dice but 50% with the second dice.

Suppose that we pick one of the dice at random so that both have the same chances of being picked, then start rolling the same dice again and again. If the outcome is six on the first roll, you wouldn't be very sure it's the loaded dice. If the outcome is also six on the second roll, you'd start thinking it probably is. After the third six, you'd start to be quite convinced.

If the outcome keeps being six, how many rolls would it take altogether (counting from the start) until the odds are at least 100:1 in favor of the loaded dice?

Tip: use the likelihood ratio (r) discussed above. In this case, r = P(6 | loaded) / P(6 | normal).

Select the correct answer

3

4

5

Submit answer