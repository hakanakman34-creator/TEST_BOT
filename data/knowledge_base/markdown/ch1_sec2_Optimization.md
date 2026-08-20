# Optimization

**Source:** https://buildingai.elementsofai.com/Getting-started-with-AI/optimization

---

# II.Optimization

Section exercisesCompletion level

[Exercise 1: Listing pineapple routes

Unanswered](#1)[Exercise 2: Pineapple route emissions

Unanswered](#2)

You may well ask “what do we mean when we talk about AI?” Is it something very advanced like deep neural networks and complex algorithms, or is it just a fancy word for any software?

Unfortunately, we can't give a precise definition. Why? Because there isn't one. The field of AI doesn't have a commonly agreed definition (we discuss this topic in some detail in [Chapter 1](https://course.elementsofai.com/1/1) of the Introduction to AI course). We argue that it's often the way the technology is being used, rather than the technology itself, that determines whether it is appropriate to call it AI or not.

Note!

## A case in point: optimization

A good example of something that can either be AI or not, depending on the use case, is optimization. As you will see, some optimization algorithms are very, very simple, and can be implemented in a few lines of code. However, we will argue that the outcome may be considered intelligent behavior, which many of us would call AI without qualms.

In an [Introduction to AI](https://course.elementsofai.com/2) (Chapter 2), we showed how various "brain teasers" or puzzles, like the Towers of Hanoi or the Chicken Crossing Puzzle, can be formulated as search problems and solved in a straightforward manner by finding a path from the starting point to the goal.

When we have the superpower of programming, we can scale this up to much bigger problems than before when we have to solve everything with a pencil and paper. We will start with an absolute classic, the so-called Traveling Salesperson Problem (or TSP, for those who love [TLAs](https://en.wikipedia.org/wiki/Three-letter_acronym)).

Note!

## An example optimization task

Imagine that you've been assigned the task to plan the route of a container ship loaded with pineapples. The ship starts in Panama, loaded with delicious Fairtrade pineapples. There are four other ports, New York, Casablanca, Amsterdam, and Helsinki, where pineapple-craving citizens are eagerly waiting. The ship must visit each of the four destination ports exactly once, but the order in which each port is visited is free. The goal is to minimize the carbon emissions, which means that a shorter route is better than a longer one.

![](/illustrations/Chapter-1/1.2_1_Optimization-task.svg)

To solve this problem, it is enough to list all the possible routes that start from Panama and visit each of the other ports exactly once, calculate the carbon emissions of each route, and print out the one with the least emissions.

Let's consider each stage separately, starting from listing all the possible alternatives. The term used by programmers is enumerate. So we'll first **enumerate** all the possible routes. Those of you who are well-versed in combinatorics (the part of mathematics that deals with combinations of finite sets of objects) will know that the number of routes is  $4 \times 3 \times 2 \times 1 =
24$ .

## Exercise 1: Listing pineapple routes

Beginner

Intermediate

Advanced

How many routes would there be if all the people in Helsinki were allergic to pineapple? In other words, what is the number of routes from a given starting point to three other ports (instead of four)?

Select the correct answer

12

8

6

Submit answer

### What this teaches us

Just listing the alternatives is not very useful but at least it helps us realize that the number of routes is starting to be so big that finding the best one manually would be a chore. There are  $24$  routes for five ports (one of which is the starting point). If some pineapples were also wanted in, say, London, it could be added in the route in five different positions, so the number of routes would become  $5 \times 24 = 120$ . With yet another destination, this number would be multiplied by 6, to get  $6 \times 120 = 720$  different routes, and so on.

Note!

The formula  $1 \times 2 \times 3 \times
...$  is called a *factorial* and it grows **really** fast. For  $10$  destinations (in addition to the starting point of Panama), the number of routes is already  $3{,}628{,}800$ . This means that very quickly a manual solution is completely out of the question.

An automatic solution using a computer can take us much further. However, without some clever strategies to reduce the workload, even a computer will choke sooner or later. Which is where the more advanced AI techniques step in. But let's not rush ahead of ourselves before we have to – let's work out our route to get the pineapples delivered to the four cities with minimal carbon emissions.

Having listed the alternatives, next we can calculate the carbon emissions for each of them. Below you'll find the distances between the ports in kilometers in a five-by-five table.

|  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- |
|  | PAN | AMS | CAS | NY | HEL |
| PAN | 0 | **8943** | 8019 | 3652 | 10545 |
| AMS | 8943 | 0 | 2619 | 6317 | 2078 |
| CAS | 8019 | 2619 | 0 | 5836 | 4939 |
| NY | 3652 | 6317 | 5836 | 0 | 7825 |
| HEL | 10545 | 2078 | 4939 | 7825 | 0 |

Let's assume that the boat is relatively modern and produces 0.020 kg of CO2 emissions per kilometer for the amount of pineapples that we are shipping. Thus, you can calculate the emissions caused by traveling from Panama to Amsterdam by first looking up the distance in the first row, second column of the table (highlighted in the above table): 8943 km, and then multiplying this with 0.020kg/km to get 178.9 kg.

## Exercise 2: Pineapple route emissions

Beginner

Intermediate

Advanced

Using the reference table, calculate the emissions produced by the following three routes. Which one produces the least emissions?

|  |  |  |  |  |  |
| --- | --- | --- | --- | --- | --- |
|  | PAN | AMS | CAS | NY | HEL |
| PAN | 0 | 8943 | 8019 | 3652 | 10545 |
| AMS | 8943 | 0 | 2619 | 6317 | 2078 |
| CAS | 8019 | 2619 | 0 | 5836 | 4939 |
| NY | 3652 | 6317 | 5836 | 0 | 7825 |
| HEL | 10545 | 2078 | 4939 | 7825 | 0 |

Select the correct answer

PAN, AMS, CAS, NY, HEL

PAN, NY, CAS, AMS, HEL

PAN, NY, AMS, CAS, HEL

Submit answer

In all of the above exercises, we had a criterion or score that ranks different alternatives so that we can always decide which is the better choice. For example, in the pineapple shipping problem, the total length of the route or the amount of carbon emissions was the criterion and we always preferred the shorter route with the lowest emissions.

The above exercises are meant to show that if we can only devise such a criterion, then the problem-solving task becomes a straightforward optimization task. This is not to say that it would necessarily be an easy task since the number of alternatives can be really, really big. The approach that we used, where we simply iterate through every single option and choose the best, is called the **brute force** approach.

Note!

## When brute force is not enough

Saying that computers are fast is an understatement. Modern processors process instructions at rates measured in gigahertz (GHz) – that is, billions of instructions per second. So we can do a lot by using a brute force approach that simply iterates through all the possible solutions. However, many of the problems we are solving are such that even the fastest computer chokes due to a phenomenon called combinatorial explosion. For any such problem, the brute force approach is too slow unless the problem size (such as the number of ports) is very small. This may mean that we have to settle for a good solution instead of the optimal one.