# The nearest neighbor method

**Source:** https://buildingai.elementsofai.com/Machine-Learning/the-nearest-neighbor-method

---

# II.The nearest neighbor method

Section exercisesCompletion level

[Exercise 15: Vector distances

Unanswered](#15)[Exercise 16: Nearest neighbor

Unanswered](#16)

Linear regression is a definite classic among the countless machine learning methods borrowed from statistics. Among the more recent methods that have been invented by computer scientists – at least more recent compared to early 1800s – the so-called nearest neighbor method is an equally classic technique.

The nearest neighbor method is just about the simplest imaginable method. However, it is not to be trifled with: an aspiring machine learning researcher tends to be humbled now and then by having their latest inventions beaten by the good old nearest neighbor method.

The nearest neighbor method can be used for both regression and classification tasks. In regression, the task is to predict a continuous value like for example the price of a cabin – whereas in classification, the output is a label chosen from a finite set of alternatives, for example sick or healthy.

In order to quantify how close an item is to another, we need to define a distance metric. The analogy implied by the word is pretty obvious: in everyday life you can say that Helsinki is closer to Stockholm than it is to New York, by calculating how many meters apart they are. The distance is calculated over a two dimensional terrain (on a surface of the globe). To simplify matters, we can pretend that the surface is flat – kind of like the Flat Earth Society! – and that the location of each city is expressed in a so-called Cartesian coordinate system. This way, distances can be calculated by adding up the squares of differences in the x- and y-coordinates, and taking the square root of the sum. For example, the distance between Helsinki and New York would then be:

```python
 $D_{HEL,NY} = \sqrt{(x_{HEL} - x_{NY})^2 + (y_{HEL} - y_{NY})^2}$
```

where  $x\_{HEL}$ ,  $y\_{HEL}$  are the coordinates of Helsinki and  $x\_{NY}$ ,  $y\_{NY}$  are the coordinates of New York. This is called the Euclidean distance. Especially for long distances, it doesn't actually give the real distance because of the curvature of the surface of the Earth (sorry, Flat Earthers!), but this is of no consequence for us because we'll be using it on abstract, non-geographical coordinates.

Perhaps you'll find it easier to read this in terms of the following Python expression:

```python
D = math.sqrt((x_hel - x_ny)**2 + (y_hel - y_ny)**2)
```

They mean exactly the same thing.

Analogously, we could calculate the difference or "distance" between cabin 1 with  $34$  square meters 10 meters from a lake, and cabin 2 with  $49$  square meters 50 meters from a lake, by considering the size in square meters, the distance to a lake and any other input features there are as the coordinates. With the above two features, the distance between cabins 1 and 2 would become:

```python
 $D_{1,2} = \sqrt{(34-49)^2 + (10 - 50)^2} = \sqrt{15^2 + 40^2} = \sqrt{1825} \approx 42.72$
```

In Python code, we could write the above as

```python
x1 = [34.0, 10.0]
x2 = [49.0, 50.0]
D = math.sqrt((x1[0] - x2[0])**2 + (x1[1] - x2[1])**2)
```

We could also incorporate the number of bathrooms et cetera to the distance calculation just by including the squared difference in the number of bathrooms in the sum inside the square root.

Mathematically, we'd call the lists of input features a vector. In coding terms, they are **lists** or one-dimensional **arrays**. In the following, we'll use both terms.

## Exercise 15: Vector distances

Beginner

Intermediate

Advanced

What is the correct Euclidean distance between these two vectors? a = [14, 3, 0.8], b = [2, 6, 0.8]

Select the correct answer

~12.37

153

13.68

Submit answer

Here is a short piece of code, using the same cabin pricing data as in the previous section. It uses training data from four cabins to predict the prices of two more cabins in the test data.

1

2

3

4

5

6

7

8

9

10

11

12

13

14

15

16

17

18

19

20

21

22

23

24

25

26

import math

import numpy as np

x\_train = np.array([[25, 2, 50, 1, 500],

[39, 3, 10, 1, 1000],

[82, 5, 20, 2, 120],

[130, 6, 10, 2, 600]])

y\_train = [127900, 222100,  268000, 460700]

x\_test = np.array([[115, 6, 10, 1, 560], [13, 2, 13, 1, 1000]])

def dist(a, b):

sum = 0

for ai, bi in zip(a, b):

sum = sum + (ai - bi)\*\*2

return np.sqrt(sum)

n\_train = len(x\_train) # number of data points in the training set

for test\_item in x\_test:

d = np.empty(n\_train) # d will hold the distances between this test data point and all the training data points

for i, train\_item in enumerate(x\_train):

d[i] = dist(test\_item, train\_item)

nearest\_index = np.argmin(d) # the nearest neighbour will be in y\_train[nearest]

print(y\_train[nearest\_index])

Enter to Rename, Shift+Enter to Preview

Reset

Run

Let's dissect the code a bit. The `outer for loop` goes through the two test data items. For each test data item we calculate the distance to each of the training data items in the `inner loop`. To calculate the distances, we've defined the function `dist`. We then find the index of the item with the shortest distance using the `np.argmin` function. This is the nearest neighbor.

If you look at the output of the above program, you'll notice that the prices predicted for the two test data items are  $€460{,}700$  and  $€222{,}100$ . When comparing the cabins the price for the first test item seems reasonable: it is the price of the last training data set cabin, which is a similar large cabin. But the price of the second test cabin is the price of the second training set cabin, even though it would make intuitively more sense for the first cabin in the training set to be the closest since they are of a similar size. Why was the second cabin then selected as the nearest neighbor?

As we mentioned, the distances are calculated using the Euclidean distance, which is the common straight-line distance of geometry. In this case, the vectors whose distance we are evaluating are defined by the numerical values of the five features. In the case of the cabins, the sizes range between  $13$  and  $130$  square meters, while the distance to the closest neighboring cabin range between  $120$  and  $1000$  meters, so it's clear that when comparing just the numerical values, the differences in distances are much bigger than the differences in the sizes. In fact, in the above case, the nearest neighbor of the  $13$  square meter cabin would have been the same  $39$  square meter cabin if we had only done the comparison based on the proximity of neighboring cabins alone.

Note!

## Which distance?

The slightly odd thing about using the Euclidean distance to compare cabins is that each dimension (or feature) is compared using the same scale. In other words, the distance between two otherwise identical cabins whose sizes differ by  $100$  square meters is the same as the distance between two otherwise identical cabins where one has neighbours  $900$  meters away, and the other one  $1000$  meters away. This might feel a little strange since a  $100$ -meter difference in this cases may be considered relatively insignificant compared to a  $100$  square meter size difference. Moreover, we could have decided to measure the area in square feet, in which case the difference of  $100$  units would have been even less significant, or in fact in square inches (one square meter is  $1550$  square inches).

This is indeed an issue that has great practical significance. The definition of 'distance' can make a big difference to the accuracy of the nearest neighbor method. Often the features are scaled so that they all have the same variance and therefore, roughly the same weight or importance in the distance calculation.

The Euclidean distance is of course just one of many different distance metrics. One simple and easily understandable (though maybe not the most often used) metric is called the Manhattan (or taxicab) metric, where the distance is calculated by considering only the absolute differences in coordinates. Think of a grid-like city with equal sized blocks: it does not matter what your choice of route is given that you are always moving closer to your goal in either direction.

## Exercise 16: Nearest neighbor

Beginner

Intermediate

Advanced

![nearest neighbor](https://moocfi.web.app/illustrations/Chapter-3/3.2-Nearest_neighbour.svg)

In the above diagram, we show a collection of training data items, some of which belong to one class (purple / stars) and some to another class (blue / circles). In addition, there are two test data items, the letters (A and B), which we are going to classify using the nearest neighbor method. To which class do the two letters belong?

If the classification is done based on the color of the single nearest neighbour:

A is purple, B is blue

A is blue, B is purple

both are blue

both are purple

If the classification is done based on the color of the five nearest neighbour:

A is blue, B is purple

A is purple, B is blue

both are blue

both are purple

In general, not related to the image above, what happens if you determine the class of a test item by the class of K neighbours, where K is equal to the number of data points you have in your training set?

It works great: you compare to more data points so you get a more precise estimation of the class.

You classify everything as what is the most prominent class.

You can’t classify anything because the algorithm only works for small number of neighbours.

Submit answer

Case

## The Yle Areena content recommender

All of us are familiar with content recommendation systems – think Netflix or YouTube. But as it turns out, commonly used recommendation algorithms are good for example at recommending popular shows (like drama) while downplaying other areas like educational or scientific content.

This is fine for most for-profit entertainment companies. But as a public broadcaster, the mission of the Finnish public broadcasting company Yle is to serve the public interest – which requires a broader range of content. With that in mind, Yle decided to build a system that recommends a diverse but still relevant range of shows to viewers who use Yle Areena, an online content platform.

**Personalization that serves a purpose**

In order to create relevant but diverse content recommendations, AI methods based on optimization and machine learning were key. The starting point was to use an existing algorithm based on collaborative filtering to take care of the content recommendations. The algorithm was then adjusted to ensure it didn’t just recommend only the most popular content from generic categories like drama, but would also suggest a broader range of shows.

**AI methods used:**

- Collaborative filtering algorithms
- Deep learning
- Reinforcement learning

**Insight from a data scientist**
> “When you work on an ongoing project that lasts for many years, you encounter different kinds of challenges than those in a one-off project. In our case, the content recommender was working well for our viewers, but we found ourselves having to explain to people inside the company why the algorithm was recommending what it did. In the end, we ended up building a dashboard for internal use so the editorial staff at Yle could see in real time why certain types of content are recommended. It’s a good lesson to remember – it’s not enough to just create a good algorithm and clear UI, you also need to be able to explain how the algorithm works and why it is trustworthy.  
>   
> This project also raises interesting ethical questions. One of our goals was to ensure that more diverse content is recommended. When we first started, we used a commonly known algorithm used by for example the most popular platforms, but we noticed in our a/b tests that it worked best only with drama and entertainment content. That's why we had to develop and implement a more Yle-specific recommendation system that would not ignore educational and cultural content. And it worked – last year we managed to increase our diversity index (a measure of how many different types of content are being viewed) while still delivering relevant content to our users.”

– Jaakko Lempinen, head of AI at Yle