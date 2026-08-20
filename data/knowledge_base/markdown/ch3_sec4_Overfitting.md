# Overfitting

**Source:** https://buildingai.elementsofai.com/Machine-Learning/overfitting

---

# IV.Overfitting

Section exercisesCompletion level

[Exercise 19: Looking out for overfitting

Unanswered](#19)

Alrighty. We have now reached a point where we understand at least some machine learning techniques, and you're probably eager to try them out. Let's go and build some cool... ALARM ALARM ALARM! What? A warning siren starts blaring with a sign 'Fasten your overfitting safety belt'. What the heck is going on?

Before we go about building any cool machine learning applications, we need to have a serious discussion about something called overfitting. Overfitting is one of the fundamental issues that should be a mandatory part of any practical machine learning course. Without understanding it, one can do a great deal of harm. So what is it?

Key terminology

## Overfitting

Simply put, overfitting means being too confident in predictions that worked in the training data. We mentioned the distinction between training data and test data in passing above when discussing linear regression and cabin prices. A linear model with five predictor variables (like cabin size, the size of the sauna, the distance to a lake etc.) adjusted to predict the prices in training data including three cabins will dutifully replicate the three prices exactly. The same applies when there are 10 predictor variables and 10 cabins, and in any situation where the number of predictor variables is the same as the sample size. Still, it is clear that the perfect 'predictions' in the training data aren't a guarantee of perfect predictions for any other data. This, in essence, is an extreme case of overfitting.

Another equally extreme case of overfitting occurs with the nearest neighbor method. Recall the cabin pricing problem again. We have some training data on cabin sales where we know the cabin details and the paid price. Let's see how the nearest neighbor method predicts the price of any one of them. Suppose one of the cabins is the first one in our example data above: 66 sq. meters, a 5 sq. meter sauna, 15 meters from a lake, with 2 indoor bathrooms, and 500 meters away from neighbors, with a price tag of €258,250. Note that this cabin is our "test data" point but it is also included in the training data. If we feed the cabin details back into the nearest neighbor method, it will simply find the exact same cabin in the training data and determine that it is the nearest neighbor of the test data point. Therefore, it will predict the price as €258,250. Since this was the price in the test data, we find that the price is predicted exactly. The same goes for any other cabin in the training data.

As you noticed, when we added more cabins in the training data than there were predictors (in our case five), the linear model could no longer fit the training data perfectly. In other words, we would say that the training error is not zero: this happens virtually always when the number of predictor variables is less than the sample size for any linear model (unless the data happen to be very special). Non-linear models, which we'll study in the next chapter, allow more flexibility but we may still get a very small training error even if the sample size is larger than the number of predictor variables.

The most important observation to make here is that a **small training error**, especially if it is obtained by fitting a complex, possibly non-linear model to a small training data set, **doesn't guarantee that the model actually predicts new data well.** In fact, a zero training error like in the case of our linear model or the nearest neighbor method, may still be followed by very poor prediction accuracy on test data that doesn't overlap with the training data.

So we've established that overfitting is not a good thing. How do we then avoid it? The first line of defense is something that some might already be familiar with from the exercises: splitting your data into training and testing data. When you train the model with one part of your original data and test its performance with another, you will have at least some idea of how well your model generalises when using unseen data. You might still have lingering doubts: was the split done in a good way? Would the performance of the model be radically different if the data were split in another way? One simple solution to this is to split the data into n different sets, and train the model n times – each time with a different combination of n - 1 sets, with the remaining set being used as a test set. This way you will get n estimates on how your selected model performs when using unseen data. This is called leave-one-out cross-validation and it is one of the simplest ways of doing cross validation.

Since overfitting is such a pain in the neck in the realm of machine learning, many people have spent time and energy to come up with ways to combat it. Most of these will be out of the scope of this course, but interested readers can look up methods like regularisation and dropout, both of which are examples of widely understood and used methods in both linear and logistic regression and neural networks.

## Exercise 19: Looking out for overfitting

Beginner

Intermediate

Advanced

Let’s for a moment imagine you have a data set on 1000 email messages labeled as either spam or not. Out of the 1000 messages, 990 are legitimate emails, and 10 are spam.

Then you split your data into training and test sets in such a way that both labels are present in both sets in equal ratios, and then train a classifier on the data.

What would you set as the baseline accuracy that your model has to outperform in order to be considered worthwhile?

Select the correct answer

50% accuracy (a random choice between spam and not spam)

99% accuracy (classify everything as the majority class)

33.3% accuracy

Submit answer