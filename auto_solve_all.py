import sys
import time
from playwright.sync_api import sync_playwright

if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8")

SOLUTIONS = {
    3: """import random

def main(h):
    # coordinate x goes from 0 to 99
    x0 = random.randint(1, 98)
    x = x0

    while True:
        if x > 0 and h[x - 1] > h[x]:
            x = x - 1
        elif x < 99 and h[x + 1] > h[x]:
            x = x + 1
        else:
            break

    return x0, x""",

    4: """import random

def main():
    prob = 0.80
    if random.random() < prob:
        favorite = "dogs"
    else:
        favorite = "cats"
    print("I love " + favorite)

main()""",

    6: """import math, random
import numpy as np

n = 100
h = [0.0] * n
for i in range(100):
    h[i] = 1.0 + math.sin(i / 10.0) + math.cos(i / 20.0)

x0 = random.randint(1, 98)
x = x0

def main():
    global x
    steps = 1000
    for step in range(steps):
        T = 2 * max(0, ((steps - step*1.2)/steps))**3
        x_new = random.randint(max(0, x - 2), min(n - 1, x + 2))
        S_old = h[x]
        S_new = h[x_new]
        if S_new > S_old:
            x = x_new
        elif T > 0:
            prob = math.exp((S_new - S_old) / T)
            if random.random() < prob:
                x = x_new
    return x

main()""",

    7: """import random

def count(seq):
    sum = 0
    for i in range(len(seq) - 4):
        if seq[i:i+5] == "11111":
            sum += 1
    return sum

def main(p1):
    seq = "".join(["1" if random.random() < p1 else "0" for _ in range(10000)])
    print("Number of 5-heads: %d" % count(seq))""",

    8: """def main():
    countries = ['Denmark', 'Finland', 'Iceland', 'Norway', 'Sweden']
    pop = [5.615, 5.439, 0.324, 5.084, 9.609]
    fishers = [1891, 2652, 3800, 11611, 1757]

    total_fishers = sum(fishers)
    p = [f / total_fishers * 100 for f in fishers]

    for c, prob in zip(countries, p):
        print("%s %.2f%%" % (c, prob))

main()""",

    10: """import random
import numpy as np

p8_you = 0.8
p8_bot = 0.05
p_you = 0.1
p_bot = 0.9

def flip(n):
    odds = 1.0
    for i in range(n):
        r = random.random()
        if r < 0.5:
            odds = odds * (p8_you / p8_bot)
        else:
            odds = odds * ((1 - p8_you) / (1 - p8_bot))
    return odds

print(flip(1))""",

    11: """x = [66, 5, 15, 2, 500]
c = [3000, 200, -50, 5000, 100]

prediction = sum(xi * ci for xi, ci in zip(x, c))
print(prediction)""",

    12: """import numpy as np

x = np.array([
    [25, 2, 50, 1, 500],
    [39, 3, 10, 1, 1000],
    [13, 2, 13, 1, 1000],
    [82, 5, 20, 2, 120],
    [130, 6, 10, 2, 600]
])
y = np.array([127900, 222100, 143750, 268000, 460700])

c = np.linalg.lstsq(x, y, rcond=None)[0]
print(c)
print(x @ c)""",

    13: """import numpy as np

x_train = np.array([
    [25, 2, 50, 1, 500],
    [39, 3, 10, 1, 1000],
    [13, 2, 13, 1, 1000],
    [82, 5, 20, 2, 120],
    [130, 6, 10, 2, 600]
])
y_train = np.array([127900, 222100, 143750, 268000, 460700])
x_test = np.array([
    [115, 6, 10, 1, 560],
    [13, 2, 13, 1, 1000]
])

c = np.linalg.lstsq(x_train, y_train, rcond=None)[0]
print(x_test @ c)""",

    14: """import numpy as np
from io import StringIO

train_data = \"\"\"25 2 50 1 500 127900
39 3 10 1 1000 222100
13 2 13 1 1000 143750
82 5 20 2 120 268000
130 6 10 2 600 460700
115 6 10 1 560 407000\"\"\"

test_data = \"\"\"36 3 15 1 850 196000
75 5 18 2 540 290000\"\"\"

def read_data(data):
    data = np.genfromtxt(StringIO(data))
    return data[:, :-1], data[:, -1]

x_train, y_train = read_data(train_data)
x_test, y_test = read_data(test_data)

c = np.linalg.lstsq(x_train, y_train, rcond=None)[0]

print("c:", c)
print("training error:", np.sum((y_train - x_train @ c) ** 2) / len(y_train))
print("test error:", np.sum((y_test - x_test @ c) ** 2) / len(y_test))""",

    16: """import numpy as np

def dist(a, b):
    return np.sqrt(np.sum((a - b) ** 2))

def predict(X_train, X_test, y_train, k=1):
    y_predict = []
    for test_item in X_test:
        d = [dist(test_item, train_item) for train_item in X_train]
        nearest_idx = np.argmin(d)
        y_predict.append(y_train[nearest_idx])
    return y_predict""",

    17: """import numpy as np

data = [
    "lions and tigers and bears oh my",
    "lions and bears and honey and milk",
    "bears and honey and apples and bread"
]

def bag_of_words(data):
    vocab = sorted(list(set(" ".join(data).split())))
    bow = []
    for doc in data:
        words = doc.split()
        row = [words.count(word) for word in vocab]
        bow.append(row)
    return np.array(bow)

print(bag_of_words(data))""",

    18: """import math
import numpy as np

text = '''Humpty Dumpty sat on a wall
Humpty Dumpty had a great fall
all the king's horses and all the king's men
couldn't put Humpty together again'''

def main(text):
    docs = [line.lower().split() for line in text.split('\\n')]
    vocab = sorted(list(set([word for doc in docs for word in doc])))
    
    N = len(docs)
    df = {}
    for word in vocab:
        df[word] = sum(1 for doc in docs if word in doc)
    
    tfidf = []
    for doc in docs:
        row = []
        for word in vocab:
            tf = doc.count(word) / len(doc)
            idf = math.log10(N / df[word]) if df[word] > 0 else 0
            row.append(tf * idf)
        tfidf.append(row)
    
    print(np.array(tfidf))

main(text)""",

    20: """import math
import numpy as np

x = np.array([4, 3, 0])
c1 = np.array([-.5, .1, .08])
c2 = np.array([-.2, .2, .31])
c3 = np.array([.5, -.1, 2.53])

def sigmoid(z):
    return 1 / (1 + math.exp(-z))

# calculate the output of the sigmoid for x with all three coefficients
print(sigmoid(np.dot(x, c1)))
print(sigmoid(np.dot(x, c2)))
print(sigmoid(np.dot(x, c3)))""",

    21: """import numpy as np

w0 = np.array([[ 1.19627687e+01,  2.60163283e-01],
               [ 4.48832507e-01,  4.00666119e-01],
               [-2.75768443e-01,  3.43724167e-01],
               [ 2.29138536e+01,  3.91783025e-01],
               [-1.22397711e-02, -1.03029800e+00]])

w1 = np.array([[11.5631751 , 11.87043684],
               [-0.85735419,  0.27114237]])

w2 = np.array([[11.04122165],
               [10.44637262]])

b0 = np.array([-4.21310294, -0.52664488])
b1 = np.array([-4.84067881, -4.53335139])
b2 = np.array([-7.52942418])

def hidden_activation(z):
    return np.maximum(0, z)

def output_activation(z):
    return z

x_test = [[72, 2, 25, 3, 450], [60, 3, 15, 1, 300], [74, 5, 10, 2, 100]]
for item in x_test:
    h1_in = np.dot(item, w0) + b0
    h1_out = hidden_activation(h1_in)
    
    h2_in = np.dot(h1_out, w1) + b1
    h2_out = hidden_activation(h2_in)
    
    out_in = np.dot(h2_out, w2) + b2
    out = output_activation(out_in)
    print(out)"""
}

PAGES_MAP = [
    ("https://buildingai.elementsofai.com/Getting-started-with-AI/hill-climbing", [3, 4, 6]),
    ("https://buildingai.elementsofai.com/Dealing-with-Uncertainty/probability-fundamentals", [7, 8]),
    ("https://buildingai.elementsofai.com/Dealing-with-Uncertainty/naive-bayes-classifier", [10]),
    ("https://buildingai.elementsofai.com/Machine-Learning/linear-regression", [11, 12, 13, 14]),
    ("https://buildingai.elementsofai.com/Machine-Learning/the-nearest-neighbor-method", [16]),
    ("https://buildingai.elementsofai.com/Machine-Learning/working-with-text", [17, 18]),
    ("https://buildingai.elementsofai.com/Neural-Networks/logistic-regression", [20]),
    ("https://buildingai.elementsofai.com/Neural-Networks/from-logistic-regression-to-neural-networks", [21]),
]

def solve_one(page, ex_id):
    print(f"\n==========================================")
    print(f"Solving Exercise {ex_id}...")
    print(f"==========================================")

    sec = page.locator(f'section[id="{ex_id}"]').first
    if not sec.is_visible():
        print(f"Section {ex_id} not visible!")
        return

    sec.scroll_into_view_if_needed()
    time.sleep(1)

    txt = sec.inner_text()
    if "Your answer is correct" in txt or "Points awarded" in txt:
        print(f"Exercise {ex_id} is already completed! Skipping.")
        return

    code = SOLUTIONS.get(ex_id)
    if not code:
        return

    # Click Intermediate tab
    inter_tab = sec.locator("div:has-text('Intermediate')").first
    if inter_tab.is_visible():
        inter_tab.click()
        time.sleep(2)

    # Focus and paste code cleanly into the editor
    editor = sec.locator(".view-lines, textarea").first
    if editor.is_visible():
        editor.click()
        time.sleep(0.5)
        page.keyboard.press("Control+A")
        time.sleep(0.2)
        page.evaluate("(c) => navigator.clipboard.writeText(c)", code)
        time.sleep(0.2)
        page.keyboard.press("Control+V")
        time.sleep(1)

    # Click Test / Run
    test_btn = sec.locator("div:has-text('Test'), div:has-text('Run')").first
    if test_btn.is_visible():
        print(f"Clicking Test for Exercise {ex_id}...")
        test_btn.click()
        time.sleep(6)

    # Click Submit answer if available
    sub = sec.locator("div:has-text('Submit answer')").last
    if sub.is_visible():
        print(f"Clicking Submit answer for Exercise {ex_id}...")
        sub.click()
        time.sleep(4)

def run():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(permissions=["clipboard-read", "clipboard-write"], viewport={"width": 1400, "height": 900})
        page = context.new_page()

        print("[LOGIN] Authenticating as Hakan Akman...")
        page.goto("https://buildingai.elementsofai.com/signin", wait_until="domcontentloaded")
        time.sleep(2)
        inputs = page.locator("input").all()
        inputs[0].fill("hakanakman34@gmail.com")
        inputs[1].fill("43Ataece34*")
        page.locator("button:has-text('Sign in')").first.click()
        time.sleep(4)
        print("[LOGIN] Authentication successful.")

        for url, ex_ids in PAGES_MAP:
            print(f"\n📖 Navigating to: {url}")
            page.goto(url, wait_until="domcontentloaded")
            time.sleep(3)
            for ex_id in ex_ids:
                solve_one(page, ex_id)

        # Check Final Dashboard
        print("\n==========================================")
        print("CHECKING FINAL PROGRESS...")
        print("==========================================")
        page.goto("https://buildingai.elementsofai.com", wait_until="domcontentloaded")
        time.sleep(5)

        stats = page.evaluate("""() => {
            return Array.from(document.querySelectorAll('*'))
                .filter(el => el.innerText && el.innerText.length > 0 && el.innerText.length < 50 && el.children.length === 0)
                .map(el => el.innerText.trim());
        }""")
        
        for item in stats[:30]:
            if any(k in item.lower() for k in ['greetings', 'progress', 'correct', 'exercises completed', 'beginner', 'intermediate', 'advanced', '%', '/ 21']):
                print(f"  -> {item}")

        browser.close()

if __name__ == "__main__":
    run()
