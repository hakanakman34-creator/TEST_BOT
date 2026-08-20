# Hill climbing

**Source:** https://buildingai.elementsofai.com/Getting-started-with-AI/hill-climbing

---

# III.Hill climbing

Section exercisesCompletion level

[Exercise 3: Reach the highest summit

Unanswered](#3)[Exercise 4: Probabilities

Unanswered](#4)[Exercise 5: Warm-up Temperature

Unanswered](#5)[Exercise 6: Simulated Annealing

Unanswered](#6)

In the previous section, we learned how to do optimization by simply going through all the possible solutions and picking the best out of them. We mentioned that this simple 'brute-force' approach may become infeasible when the number of alternatives grows astronomically large. Going further requires smarter techniques. One of them is called hill climbing.

The basic idea can be illustrated by the following analogy. Imagine you're wandering in the Nordic forests and enjoying the clean and wild nature. However, you may want to make a phone call to your friend to let them know you're ok – or perhaps you feel the need to share a beautiful photo on Instagram to get a few more followers. In the wild, cell phone coverage can sometimes be limited, so you look for a hilltop where the reception is better. In between the trees, you can't quite see where the highest nearby hill is, but you can always try to walk uphill from where you are, and hope that as long as you keep going up, you'll find a good spot.

Key terminology

## The hill climbing method

The above strategy amounts to what is called the hill climbing method. In optimization terms, your current location would be a specific solution, and the current elevation (measured in meters from the sea level, for example) would be the value of the optimization criterion. The different directions in the forest would correspond to small changes in the current solution.

Obviously, you may not find the highest hilltop, and if you follow this strategy very strictly and allow yourself to only go up, you may well end up on a small bump instead of an actual hill at all. The same goes for the hill climbing technique in optimization: it doesn't guarantee that you find the absolute best solution, just a solution that can't be improved with a small change. The starting point makes all the difference: if you are fortunate enough to start near the highest peak, you'll probably find it.

To better understand the idea, we'll start by considering a simple scenario involving actual hill climbing. Our fearless hero, the mountaineer Venla Gustafsson, is determined to conquer another mountain. Unfortunately, she has forgotten to take her eyeglasses with her and she can only see as far as her arm can reach. So she just climbs upwards and once she reaches a summit, she stops. Let's see what happens.

![](/illustrations/Chapter-1/1.3_1-Hill-climbing.svg)

You should be able to see that Venla will reach the nearby summit marked by 'x', which is however, not the highest summit of the mountain. Venla is disappointed but not disheartened. She asks you to take her to a point on the mountain from where she can reach the highest summit by only going upwards.

## Exercise 3: Reach the highest summit

Beginner

Intermediate

Advanced

Adjust the slider to mark the region that will ensure that Venla reaches the highest summit. Venla will start at a random position inside the region and climb up, either left or right, to the highest peak there.

Note: You should drag and resize the slider in order to select the correct answer.

![resize arrow](/resize_arrow.svg)

![resize arrow](/resize_arrow.svg)

Submit

One problem with the hill climbing method is that we can easily get stuck in a good but not optimal solution. These are called 'local optima' (note: the plural form of optimum is optima), whereas the absolute best solution is called the 'global optimum.' (Sometimes there may be several equally good, best solutions, in which case, we should also say global optima.)

Key terminology

## Greedy solutions

The simple hill climbing solution where we only go upwards is often said to be a greedy method: it greedily optimizes the short term gain and refuses to incur some temporary loss even if it would lead to better long-term gain.

Many solutions have been devised to get around this issue. And we really mean, many solutions – hundreds of solutions. The field of optimization has become somewhat of a zoo where exotic algorithms roam wild: ant colony algorithms, genetic algorithms, simulated annealing, tabu search, and cuckoo search (we kid you not), just to give a few examples.

Key terminology

## Simulated annealing

One of the simplest and most effective solutions is simulated annealing. It was invented by Scott Kirkpatrick, Daniel Gelatt, and Mario P. Vecchi in 1983 taking inspiration from metallurgy, where cooling a metal object slowly allows its crystal structure to find a minimum energy configuration. The method is remarkably simple. Instead of only allowing changes that improve the solution (go uphill), some changes that make it worse (go downhill) are also allowed with some probability. The probability of allowing a downwards transition depends on two things: how much downwards it goes and a so called 'temperature.' The higher the temperature, the higher the probability of allowing a downhill move. The idea is to start at a high temperature so that the changes are more or less random, but to gradually decrease the temperature so that eventually, the probability of going downwards becomes vanishingly small.

Let's first practice using randomness in Python because we'll need it to implement simulated annealing. If you are not doing the programming exercises, you can [skip](#4) this part. The following program prints out the word 'dog' with  $20\%$  probability.

```python
import random
prob = 0.20

if random.random() < prob:
    print('dog')
```

Why does it print 'dog' with  $20\%$  probability? The idea is to draw a random value between  $0.0$  and  $1.0$  – that's what the function random() in module random does – and to check whether it is less than the required probability value expressed as a decimal number. For example, the probability that the random value falls between  $0.0$  and  $0.5$  is  $50\%$ . The probability that the value falls between  $0.5$  and  $1.0$  is also  $50\%$ . The probability that it falls between  $0.0$  and  $0.2$  is  $20\%$ , and so forth.

Instead of "with 20% probability" we could have said "with probability 0.2". We also tend to use expressions like "in one out of five cases" or "two out of ten cases." All of these mean the same thing. Note that "two in ten cases" doesn't necessarily mean that something will occur in exactly two cases in ten repetitions. Rather, it simply means that in the long run, the frequency will be two out of ten, which is one way to define probability.

## Exercise 4: Probabilities

Beginner

Intermediate

Advanced

We will use probability to make our optimization techniques better by helping them escape local optima. Consider the following small-scale example. The goal is to have a ball land at the lowest point, marked by B below, on a bumpy surface.

![](https://moocfi.web.app/illustrations/Chapter-1/1.3_Exercise 4_Probability.svg)

Note that here lower is better, so we are doing the exact opposite of the hill climbing example where the goal was to go up.

The ball is initially in point D, which is a local optimum. Suppose the you can shake the surface to make the ball bounce around. If you shake the surface gently, the ball will be unlikely to escape its initial position D. If you give the surface a single very strong jerk, the ball will bounce randomly and then roll down the hill to a local optimum which may or may not be the global optimum B.

Which of the following shaking strategies you think will most likely succeed in having the ball land at the lowest point B after you stop?

Select the correct answer

Shaking very gently all the time

Shaking first gently and then gradually more strongly

Shaking first strongly and then gradually more gently

Shaking strongly all the time

Submit answer

The idea of simulated annealing is similar to greedy search in that the optimization proceeds iteratively, gradually moving towards better (higher scoring) solutions. The crucial difference is that in simulated annealing, a new solution may sometimes be accepted even if has a lower score than the current solution. This is done by introducing randomness in the acceptance rule: a new solution that has a lower score than the current one is accepted with a probability that depends on the difference between the new and the current scores.

Note!

## Simulated Annealing: the math

The more math inclined among you may take pleasure in the mathematical details, but even if you don't, the following is doable if you just think of it as a recipe for turning a few numbers into decisions. The probability of accepting the new solution with score  $S\_{new}$  when the current solution has score  $S\_{old}$  is given by the formula

```python
 $prob = exp(–(S_{old} – S_{new}) \div T)$
```

where T is the temperature. (Remember that the temperature is an abstract concept that ideally starts high and gradually decreases towards zero.) The function  $exp(x)$  is the exponent function which can also be written mathematically as  $e^x$  (the so called Euler's constant  $e ≅ 2.71828$  raised to power  $x$ ). In Python, the function is found for example in the `math` library, so you'll have to write `import math` in your code and refer to the function as `math.exp`.

## Exercise 5: Warm-up Temperature

Beginner

Intermediate

Advanced

Let’s work with the acceptance probability above exp(–(S\_old – S\_new)/T).

Note: don’t worry about the math, your computer can do the actual calculation – you’ll just need to fill in the right numbers.

Suppose our system has a current “score” where S\_old has the value of 205 (for example, our score could be height in meters if we are literally talking about hill climbing example). The score we want (S\_new) should have a value of 196. We have set our temperature T at 5.

Using simulated annealing, there is a possibility for us to accept this new score even if it is not immediately higher in score than the current score.

In this situation, what’s the probability we will choose the new score?

Hint: You can calculate these formulas using most web browsers by typing the equations in the search bar.

Select the correct answer

0.17

-1.8

0.83

Submit answer

Let's see how this all works in practice.

Below is a small widget that you can play with. It shows a randomly generated landscape with multiple local optima (smaller peaks). The highest peak is marked with a purple flag. The current solution is marked by a white flag. The height or score of the highest peak and the current solution are also displayed as numbers.

When you click the "Start simulated annealing" button at the bottom, the current solution starts moving about. On each step, a new proposed solution is chosen randomly somewhere near the current solution, and it is either accepted or rejected according to the simulated annealing rule. The temperature that determines how often moves are accepted that take the current solution down the hill can be adjusted by using the slider just below the map.

Go ahead and try the widget. When you set the temperature very high, the search should become essentially a random walk, wandering around with no aim to go either higher or lower. When you set the temperature to zero, the search should shoot straight up towards a nearby local optimum. Neither seems to take you to the highest peak except perhaps with a fair amount of luck. If you like, you can try and see what strategies help you get to the highest peak: should you start with a low temperature and gradually increase it, or the other way around?

Temperature: 49

LowHigh

Steps

1

![](/illustrations/icons/play-circle.svg)Start Simulated Annealing

## Exercise 6: Simulated Annealing

Beginner

Intermediate

Advanced

To understand what role temperature plays, it's worthwhile to pause here for a second to think about and answer the following questions:

What happens when we increase the temperature value to a ridiculously large number?

we reject all new solutions

we only accept new solutions when they are better than the current one

we only accept new solutions when they are worse than the current one

we accept all new solutions

What happens if we set the temperature as close as possible to 0?

we reject all new solutions

we only accept new solutions when they are better than the current one

we only accept new solutions when they are worse than the current one

we accept all new solutions

Submit answer