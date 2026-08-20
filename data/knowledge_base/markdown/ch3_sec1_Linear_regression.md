# Linear regression

**Source:** https://buildingai.elementsofai.com/Machine-Learning/linear-regression

---

# I.Linear regression

Section exercisesCompletion level

[Exercise 11: Real estate price predictions

Unanswered](#11)[Exercise 12: Least squares

Unanswered](#12)[Exercise 13: Predictions with more data

Unanswered](#13)[Exercise 14: Training data vs test data

Unanswered](#14)

According to a popular quip that circulates on Twitter:

- When fundraising: it's AI
- When recruiting: it's machine learning
- When implementing: it's linear regression

In fact, we think that the reason why this not-exactly-killing-you-with-laughter kind of a joke has become so popular is that there is an element of truth in it. It is only sensible to use a more general term, such as AI, when giving an elevator pitch to a potential investor. It is wise to use a more specific term when recruiting to get experts in the right area, and in most of today's AI business, the subarea of AI that is most relevant is machine learning. And in surprisingly many practical applications of machine learning, linear regression with the right data is an extremely powerful technique.

### The types of machine learning

Before we jump into the topic of machine learning and linear regression, we should quickly review the types of machine learning.

### Supervised learning

In supervised learning you know what the answer is, and you try to build a model to generate correct answers. For example: you have apartment price data where you know at which price apartments have been sold and some properties of the apartments, like the size in square meters, the number of floors etc. Your model would use these properties to predict the price of an apartment.

A supervised learning problem can be for example a classification problem (I have photos of dogs, cats, and parrots, and I want to build a model to detect if the animal in a given picture is a dog, cat, or a parrot), or a regression problem (I have historical data on my class showing how many hours each student studied for the exam and what grade they got, and I want to model this relationship)

### Unsupervised learning

In an unsupervised learning setting there is no answer, at least not one you know of. Your model tries to find structure in your data, or generate representations of your data. For example you have a video streaming service, and you have user data showing what videos your users have watched. You can then use this data to group your videos or users based on their profiles. The key point here is there is no ground truth for these groupings supplied by you. It might be true that there in fact are only three types of viewers in your system, but when your problem is an unsupervised problem, it means you do not know this beforehand.

Another example would be to group your video service streaming users into different clusters based on their behavior to get some insight into your user base: you could try to find different types of profiles that could benefit from different kinds of service.

### Reinforcement learning

Reinforcement learning is probably the closest to what most people think of (in broad terms) when it comes to artificial intelligence. In reinforcement learning you have “agents” that operate in an environment in a way that maximizes some kind of reward. An example of an agent would be software that controls your player character in a famous 2d side scrolling platform game. The reward is defined as the final score when passing a level. The agent is then trying to formulate rules for its behavior that maximize its score: this might include behavior that seeks to pick up score increasing power ups and avoiding hitting enemies and so on.

A more recent example of a reinforcement learning set up is DeepMind’s AlphaGo and its variations, which is a reinforcement learning system that can play the board game Go and has surpassed the best human players in skill.

Now with that review out of the way, let's return to linear regression:

Note!

## Linear regression

The idea of linear regression is explained in the [Introduction to AI](https://course.elementsofai.com/4/3). We will again assume you know the basic idea already. If not, you can take a look at the material in the Introduction to AI. Here we will only give a condensed refresher.

The general problem for which linear regression is one solution among many, is regression. The task is to predict a numerical value given a set of input values. For example, to predict the price of a mökki (a Finnish cabin) based on different features such as the size in square meters, the distance to the nearest neighbours, the condition (measured on some numerical scale), and so on.

Key terminology

We will use the term input or feature for the data that are used to obtain the prediction, and we use the term output or response for the thing to be predicted. For example, the size of the cabin is a feature (or an input), and the price is the output (or the response). Usually we have some data that contains both the input values as well as the response, and our goal is to adjust the model so that its output matches the actual response values as well as possible.

In linear regression, the prediction is calculated using a linear model where each increment of a feature that is variable by some fixed amount increases or decreases the predicted output by the same amount. This amount can be different for each feature. So for example, if the predicted price of a cabin is  $€400{,}000$ , then all other things being equal, each one square meter increment in the size will increase the predicted price by the same amount, say,  $€4000$ ; and therefore, a two square meter increment will increase the price by  $€8000$ , a three square meter increment by  $€12{,}000$ , and so on.

The same goes for the number of indoor toilets, meaning there is a certain amount, say  $€2000$ , by which the predicted price increases for each toilet. The opposite is also true for coefficients which are negative: for example in our case of cabins, the shorter the distance from the cabin to a body of water (say, a lake), the higher the price of the cabin. With a negative coefficient for that variable, each added meter of distance from the cabin to the body of water lowers the price by a fixed amount.

Note!

The cabin pricing model is a good example of the fact that the linear regression model is not necessarily a very good model. It is clear that the change in the price that comes from being closer to water is likely to be different for cabins of different sizes. The linear regression model is not able to capture this without special tricks. One such trick would be to change the predicted variable to be the price per square meter. If the price per square meter increases as you get closer to water, the total price of larger cabins would increase more than that of small cabins.

The formula used in linear regression in an example case with three variables and three coefficients has the form  $c\_1 \times x\_1 + c\_2 \times x\_2 + c\_3
\times x\_3$ , where there are three coefficients  $c\_1$ ,  $c\_2$ , and  $c\_3$  that correspond to the three input  $x\_1$ ,  $x\_2$ , and  $x\_3$ . The increase in the prediction resulting from increasing one of the inputs by one unit (for example, one square meter) is given by the corresponding coefficient. The number of inputs doesn't have to be three, of course, but the number of coefficients is always the same as the number of inputs. Often we include a so-called intercept term in the model too, in which case it becomes like this:

```python
 $a +
            c_1 \times x_1 + c_2 \times x_2 + c_3 \times x_3$
```

where "a" is the intercept term.

The purpose of the intercept term is to make it possible to increment (or reduce if the intercept value is negative) the predicted values by a constant amount independently of the inputs.

Below you'll find a simple program that produces predictions about cabin prices. (Disclaimer: The program is meant for demonstration purposes only. Don't blame us if you lose money by trusting its predictions!) You can modify the input values to get predictions for different cabins.

The cabin details, namely size ( $66 m^2$ ), size of the sauna ( $5 m^2$ ), distance to water ( $15 m$ ), number of indoor toilets ( $2$ ) and the proximity of the nearest neighbour ( $500 m$ ) are specified as the elements of the list  $x$ . The corresponding coefficients are specified in the list  $c$ . The elements of the list  $x$  are the inputs  $x\_1$ , ..., and  $x\_5$ , while the elements of  $c$  are the coefficients  $c\_1$ , ...,  $c\_5$ . Note that in this example we don't use the intercept term.

1

2

3

4

5

6

7

8

9

# input values for one mökkis: size, size of sauna, distance to water, number of indoor bathrooms,

# proximity of neighbours

x = [66, 5, 15, 2, 500]

c = [3000, 200 , -50, 5000, 100]     # coefficient values

prediction = c[0]\*x[0] + c[1]\*x[1] + c[2]\*x[2] + c[3]\*x[3] + c[4]\*x[4]

print(prediction)

Enter to Rename, Shift+Enter to Preview

Reset

Run

As you see, the predicted price is  $€258{,}250$ . Feel free to play around with the code. You won't break anything and you can always reset the code to its original state to start again.

## Exercise 11: Real estate price predictions

Beginner

Intermediate

Advanced

```python
# input values for one mökkis: size, size of sauna, distance to water, number of indoor bathrooms, 
# proximity of neighbours

x = [66, 5, 15, 2, 500]
c = [3000, 200 , -50, 5000, 100]     # coefficient values

prediction = c[0]*x[0] + c[1]*x[1] + c[2]*x[2] + c[3]*x[3] + c[4]*x[4]

print(prediction)
```

You can use the above piece of code to calculate these, or use pen and paper.

What would the predicted price of a cabin be with the following details?
Size: 85 m2, size of the sauna: 10m2, distance to a lake: 15m, number of indoor toilets: 1, distance to next door neighbor: 100m

86,590 eur

152,000 eur

271,250 eur

What would the predicted price of a cabin be with the following details? Size: 155m2, size of the sauna: 15m2, distance to a lake: 5m, number of indoor toilets: 1, distance to next door neighbor: 200m.

152,000 eur

320,500 eur

492,750 eur

Which increases the price of a cabin more?

being 10 meters closer to a lake and having an extra indoor toilet

being 10 square meters larger in size and having a neighbor 100 meters further away

Submit answer

The cumbersome sum `c[0]*x[0] + c[1]*x[1] + c[2]*x[2] + c[3]*x[3] + c[4]*x[4]` can be easily replaced by a for loop. However, there are even more elegant ways to do this using the numerical computation package `numpy`.

1

2

3

4

5

6

7

import numpy as np

x = np.array([66, 5, 15, 2, 500])

c = np.array([3000, 200 , -50, 5000, 100])

print(x @ c)

Enter to Rename, Shift+Enter to Preview

Reset

Run

This solution works for any number of inputs. The `@` operator does the same job as the function called `np.dot(x, c)`. The function name `dot` comes from the fact in linear algebra, the mathematical operation of multiplying together the respective elements and adding them up is called a "dot product".

The beauty of linear algebra – which is basically the art of operating with `arrays` (or vectors and matrices as they are called in mathematics) – shows even better when we apply the above calculations on multiple cases in one go. So instead of editing the program each time to update the data to process the next cabin, and re-running to get the predictions one at a time, we can collect multiple cases in a two-dimensional array and see what happens.

1

2

3

4

5

6

7

8

9

import numpy as np

x = np.array([[66, 5, 15, 2, 500],

[21, 3, 50, 1, 100]])

c = np.array([3000, 200 , -50, 5000, 100])

print(x @ c)

Enter to Rename, Shift+Enter to Preview

Reset

Run

It works! Nice. Notice the double brackets in the row where the inputs are assigned to variable `x`. The `array` is constructed from a list of lists where each of the two lists contains the five input values for one cabin. The `numpy array` then becomes two-dimensional with each row corresponding to a cabin and each column to an input (for example, the size in square meters, which is the first column).

So far we have used straightforward calculations to obtain price estimates, but that is actually not the most impressive thing you can do with linear regression. Things get interesting when we flip things around. Suppose we know the inputs (the features of the cabin) and the outputs (the final prices), and we'd like to know how each of the features affects the price. In other words, we'd like to estimate the coefficients from data containing the inputs and the output for a number of cabins.

We can hardly ever find coefficients that make the model perfectly predict the outputs in the data because the actual prices also depend on numerous other factors than the ones included in our model as features (size, size of sauna and so on). So two cabins with exactly the same features may end up being sold for different prices. Or it may happen that even though the size of the cabin normally has a positive dependence (larger means higher price), sometimes a larger mökki is more affordable than a smaller one even if the other features are fixed.

Note!

There are various reasons why models don't generally perfectly capture the underlying phenomenon. These include noise (random, unsystematic disturbances), confounding variables (features that are associated with both the inputs and the outputs), selection bias (some data points are more likely to end up in the data used to build the model than others), and so on. This means that you should always be critical about the model and its predictions. This requires understanding the context in which the model is used and the possible biases in the data.

Estimating the parameters in linear regression is one of the classical problems in statistics and machine learning, and the most classical solution to this classical problem is the so-called least squares method proposed by Legendre and Gauss in the beginning of the 1800s. Clearly the term machine learning wasn't used then but it is not unusual that new fields (like machine learning and AI) adopt methodology from existing fields (like statistics).

The reason why the method is called least squares is that what it does is to optimize the coefficients so as to minimize the squared differences between the outputs of the model and the observed response values. We calculate the difference between the predicted and observed output values for each of the items in the data, take the square – remember that  $x \times x = x^2$  is called the square of  $x$  – and add the squares up. The coefficients are chosen so that this sum of squares is the least possible: hence, method of least squares. The least squares method solves this problem exactly and efficiently. Technically, this involves some matrix algebra and we won't go into the details. Fortunately, there are plenty of Python packages that have ready-made implementations of it.

Below is a widget that visualizes how least-squares works. Try generating random datasets, and predicting what the least squares line will be (guided by minimizing the predicted error). How close can you get to the least squares fit?

Tip: When generating datasets below, you'll notice that some points are very scattered. But least squares still tries to model them as a line. This is a good indicator to figure out on which datasets to apply a linear model like least squares, and on which datasets it doesn't make sense!

Predicted Line Error

15.6

Least Squares Fit Error

-

Predicted Line: y = 0.0 + 0.0 \* x

a:

b:

Least Squares Fit Line: y = 0.0 + 0.0 \* x

![](/illustrations/icons/play-circle.svg)Refresh Data

![](/illustrations/icons/play-circle.svg)Least Squares Fit

 Beginner Exercise Dataset

## Exercise 12: Least squares

Beginner

Intermediate

Advanced

Suppose we have a data set of three points in the format of (x, y): (0, 5), (2, 9.6), and (3.2, 13.6). Your colleagues have built three different models to fit the data, all of the form y = a + b\*x. They have given you the coefficients of their models, and they are as follows:

a) a=0.5, b=3.2

b) a=0, b=1.9

c) a=7.6, b=1.9

Which of the coefficients gives the smallest squared error? You can use the "Beginner Exercise Dataset" in the above widget to help you calculate the error!

Select the correct answer

a=0.5, b=3.2

a=0, b=1.9

a=7.6, b=1.9

Submit answer

Here's an example of the least squares method. We use five cabins as data. The data is as follows:

|  | size | size of the sauna | distance to water | number of indoor bathrooms | proximity of neighbours | price in € (output) |
| --- | --- | --- | --- | --- | --- | --- |
| cabin 1 | 25 | 2 | 50 | 1 | 500 | 127,900 |
| cabin 2 | 39 | 3 | 10 | 1 | 1000 | 222,100 |
| cabin 3 | 13 | 2 | 13 | 1 | 1000 | 143,750 |
| cabin 4 | 82 | 5 | 20 | 2 | 120 | 268,000 |
| cabin 5 | 130 | 6 | 10 | 2 | 600 | 460,700 |

To obtain the coefficient estimates, we call function `lstsq` (for least squares) in module `linalg` of the `numpy` package.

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

import numpy as np

x = np.array([

[25, 2, 50, 1, 500],

[39, 3, 10, 1, 1000],

[13, 2, 13, 1, 1000],

[82, 5, 20, 2, 120],

[130, 6, 10, 2, 600]

])

y = np.array([127900, 222100, 143750, 268000, 460700])

c = np.linalg.lstsq(x, y)[0]

print(c)

print(x @ c)

Enter to Rename, Shift+Enter to Preview

Reset

Run

Note that the coefficient values are extracted from the return value of `lstsq` as the first element (or the "zeroth" element in Python's indexing) by writing `[0]` at the end of the call. We don't have use for the other return values, which include information about how well the model fit the data because we can check it by ourselves.

Also note that we print out both the coefficient estimates (with values  $3000$ ,  $200$ ,  $-50$ ,  $5000$ , and  $100$ ) and the values predicted by plugging in these values in the model and using the `@` operator as before.

Let's first look at the coefficient estimates. The value  $3000$  of the first coefficient means that each square meter increase in the size adds  $€3000$  to the price. The value  $-50$  of the third coefficient means for each meter you are further from the lake, the price of the cabin goes down  $€50$ , or conversely for each meter you are closer to the body of water you have to pay  $€50$  more.

The second output was the set of predicted prices for the five cabins in the data:  $127{,}900$ ,  $222{,}100$ ,  $143{,}750$ ,  $268{,}000$ , and  $460{,}700$ . As you probably noticed, these are exactly the same numbers as given in the data as the `array y`. So why did we say earlier that the linear regression model will not be able to predict perfectly?

The explanation to the unexpected perfect predictions in these five cases is that the model is always able to perfectly match the output values used as the data if the number of cases is less than or equal to the number of coefficients in the model. In the above example, both are five so the perfect match is actually no surprise after all.

## Exercise 13: Predictions with more data

Beginner

Intermediate

Advanced

Here's a simple widget that you can use to add more data and fit the linear regression model automatically.

Use the widget to add the details of a sixth cabin so that the data is as follows. Observe how the regression model adapts to your newly inputted data and changes the cabins' predicted prices.

|  | size | size of the sauna | distance to water | indoor bathrooms | proximity of neighbors | price in € (output) |
| --- | --- | --- | --- | --- | --- | --- |
| cabin 1 | 25 | 2 | 50 | 1 | 500 | 127,900 |
| cabin 2 | 39 | 3 | 10 | 1 | 1000 | 222,100 |
| cabin 3 | 13 | 2 | 13 | 1 | 1000 | 143,750 |
| cabin 4 | 82 | 5 | 20 | 2 | 120 | 268,000 |
| cabin 5 | 130 | 6 | 10 | 2 | 600 | 460,700 |
| cabin 6 | 115 | 6 | 10 | 1 | 550 | 407,000 |

## Train the model

|  | size (c1) | size of sauna (c2) | distance to water (c3) | indoor toilets (c4) | nearest neighbour (c5) | actual price (€) | predicted price (€) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| cabin 1 | 25,00 | 2,00 | 50,00 | 1,00 | 500,00 | 127.900,00 | 127.900,00 |
| cabin 2 | 39,00 | 3,00 | 10,00 | 1,00 | 1.000,00 | 222.100,00 | 222.100,00 |
| cabin 3 | 13,00 | 2,00 | 13,00 | 1,00 | 1.000,00 | 143.750,00 | 143.750,00 |
| cabin 4 | 82,00 | 5,00 | 20,00 | 2,00 | 120,00 | 268.000,00 | 268.000,00 |
| cabin 5 | 130,00 | 6,00 | 10,00 | 2,00 | 600,00 | 460.700,00 | 460.700,00 |
| cabin 6 |  |  |  |  |  |  | N/A |

## Estimated Coefficients

c13.000,00

c2200,00

c3-50,00

c45.000,00

c5100,00

What happens to the predictions of the prices of the first five cabins?

they stay the same

they become more accurate

they become less accurate

Submit answer

As you can see, the coefficient estimates changed somewhat: for example, the effect of size changed from  $€3000 /m^2$  to  $€2989.6 /m^2$ . Even more interestingly, the predicted prices for the five cabins that were included in the data before changed as well: they are no longer exactly the same as the numbers given in the data even though they are not very far from them either.

What has happened above is that adding the sixth cabin in the data led to a change in the model and the price predictions were adjusted.

Note!

## Shouldn't more data lead to better predictions, not worse?

Well, yes and no. This question may have popped into your head and rightly so. If you have heard people talk about machine learning, you have probably heard how large corporations that have massive amounts of data have the upper hand because they can build better models and predict for example user behavior more accurately. In the above example, we had perfect predictions when we had only five cabins in the data set, but when we got a sixth cabin, the accuracy decreased.

The explanation for this has to do with a distinction between training data and test data. In the above example, we were evaluating the prediction accuracy on the same data as we trained the model on. This is not a real use case because obviously we don't really need to "predict" any of the numbers that we already have. The real test will come when we use the trained model to predict the prices of new cabins that are not in the training data. We'll return to this very important issue and its implications on machine learning later.

## Exercise 14: Training data vs test data

Beginner

Intermediate

Advanced

Let's see how the model can be used to predict the prices of cabins not in the training data. Use the widget below to predict the prices of the following cabins. This time the coefficients are fixed so that whatever new data you enter, it doesn't affect the model:

|  | size | size of the sauna | distance to water | number of indoor bathrooms | proximity of neighbors | actual price |
| --- | --- | --- | --- | --- | --- | --- |
| cabin 7 | 36 | 3 | 15 | 1 | 850 | 196000 |
| cabin 8 | 75 | 5 | 18 | 2 | 540 | 290000 |

## Test the model

|  | size (c1) | size of sauna (c2) | distance to water (c3) | indoor toilets (c4) | nearest neighbour (c5) | predicted price (€) |
| --- | --- | --- | --- | --- | --- | --- |
| cabin 7 |  |  |  |  |  |  |
| cabin 8 |  |  |  |  |  |  |

Why are there errors now even though we were able to fit the prices of five cabins perfectly earlier?

because there are only two cabins in this data set

because now we have estimated the coefficients from one set of cabins and predicted the prices of another set of cabins

because the sizes of the cabins in this case (40m2 and 220m2) are too far apart

Submit answer