# The Bayes Rule

**Source:** https://buildingai.elementsofai.com/Dealing-with-Uncertainty/the-bayes-rule

---

# II.The Bayes Rule

Section exercisesCompletion level

[Exercise 9: Block or not

Unanswered](#9)

In the previous section, we used conditional probability to make inferences about something we didn't know based on a specific piece of information. To recap, what we didn't know was the nationality of the lottery winner and the piece of information that we made use of was the fact that the winner was a fisher.

There is a specific way to calculate such conditional probabilities that is particularly useful in many applications, namely the Bayes rule. The often-used formula for the Bayes rule is:

```python
 $P(A \mid B) = \frac{P(B \mid A) P(A)}{P(B)}$
```

If we use specific events in place of  $A$  and  $B$ , we get for example:

```python
 $P(Denmark \ | \ fisher) = P(fisher \ | \ Denmark) \ P(Denmark) \div P(fisher)$
```

$P(Denmark \mid fisher)$  stands for the probability of a person being Danish, given that they are a fisher. To calculate it, we now need numerical values for the three quantities on the right, namely $P(fisher \mid Denmark)$ ,  $P(Denmark)$  and  $P(fisher)$ .

The first term is the probability that a random person is a fisher given that they live in Denmark. This we calculated in the previous section to be about  $0.034\%$ . The second term is the probability that a random person lives in Denmark, considering the Nordic countries only at this time, which we also have already calculated and found to be about  $21.5\%$ .

The third and the last term that we need is the one that may sometimes require a bit of work to figure out. Here, it is quite straightforward to calculate by adding up the number of fishers in all five countries, which gives  $21{,}711$ , and dividing this by the total population of the said countries,  $26{,}067{,}000$ . This too we have already calculated and it can be found in the first table of the previous section: about  $0.083\%$ .

For the calculations, we'll write the probabilities as plain decimal numbers instead of percentages (just divide each percentage by  $100$ ). So here's the formula with the above numbers substituted in the correct places:

```python
 $P(Denmark \ | \ fisher) = 0.00034 \times 0.215 \div 0.00083 = 0.088$
```

(rounded to three decimal places), or about  $8.8\%$ . Recall that we already knew the result since we had calculated it without the Bayes rule above. (If you have an eye for details, you may have noticed that we actually got the result  $8.7\%$  earlier. This is caused by rounding errors – had we used a more accurate value for the proportion of fishers in Denmark than  $0.00034$ , we would have gotten the same result,  $8.7\%$ , also here. This illustrates the importance of using a sufficient number of digits especially for small numbers. With computers, it's much easier to maintain high precision since we don't have to actually write down the numbers, although there are cases where floating point rounding errors become problematic as well.)

The good news is that we got the right result, but you are probably wondering why on Earth we went to the trouble of using the Bayes rule since there was a direct way to reach the same result? The answer is that we wanted to illustrate the use of the Bayes rule so that we could use it later in other cases. It is often the case that we know the three terms on the right side of the Bayes rule but we don't know the terms required for the direct calculation. Typical cases like this include medical diagnosis (see for instance the breast cancer screening example in the [Introduction to AI](https://course.elementsofai.com/3/2)) and other scenarios where we know the probability of the effect (test result) given its cause (a medical condition), but not the other way around.

![social media bots](/illustrations/Chapter-2/2.2-Social_media_bots.svg)

## Exercise 9: Block or not

Beginner

Intermediate

Advanced

Let's suppose you have a social media account on Instagram, Twitter, or some other platform (just in case you don't, it doesn't matter. We'll fill you in with the relevant information). You check your account and notice that you have a new follower – this means that another user has decided to start following you to see things that you post. You don't recognize the person, and their username (or "handle" as it's called) is a little strange: John37330190. You don't want to have creepy bots following you, so you wonder whether to block them. To decide whether you should block the new follower, you decide to use the Bayes rule!

Let's assume that 5% of your new followers are bots: this can be written as

```python
P(bot) = 0.05.
```

Let's also assume that 80% of bot accounts have a username that includes an 8-digit number (like 37330190):

```python
P(8-digits | bot) = 0.8
```

The last term that is required is the probability that a new follower (either a bot or not) has an 8-digit number in their username. Assume this to be:

```python
P(8-digits) = 0.041.
```

Calculate the probability that the new follower is a bot, P(bot | 8-digit), using the Bayes rule: P(A | B) = P(B | A)P(A)/P(B). The values of the three terms that are needed are found above. Choose the right answer (rounded up to one decimal digit):

Select the correct answer

0.16% (probability 0.0016)

5% (probability 0.05)

97.6% (probability 0.976)

Submit answer

We'll demonstrate another example use case for the Bayes rule in the next section, namely document classification, using the classic example of a spam filter.