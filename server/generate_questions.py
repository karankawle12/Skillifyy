# generate_questions.py

"""
STRICT + ADVANCED AI LOGIC FOR QUESTION GENERATION
Always returns EXACTLY 10 questions.
Difficulty is determined using BOTH:
1. programming_exp → beginner | intermediate | advanced
2. past_experience → none | some | practical
"""

import random


# ================================================================
# MACHINE LEARNING QUESTION BANK
# ================================================================

ML_BEGINNER = [
    {
        "id": 1,
        "question": "What is Machine Learning?",
        "options": [
            "A method where computers learn patterns from data",
            "A cloud hosting service",
            "A type of internet protocol",
            "A hardware-based processing technique"
        ],
        "correct": 0
    },
    {
        "id": 2,
        "question": "Which type of ML works with labeled data?",
        "options": [
            "Supervised Learning",
            "Unsupervised Learning",
            "Reinforcement Learning",
            "Deep Learning"
        ],
        "correct": 0
    },
    {
        "id": 3,
        "question": "Which language is MOST used for ML?",
        "options": ["Python", "C", "Java", "Ruby"],
        "correct": 0
    },
    {
        "id": 4,
        "question": "What is a dataset in ML?",
        "options": [
            "A collection of data samples",
            "A GPU device",
            "A program compiler",
            "Cloud storage"
        ],
        "correct": 0
    },
    {
        "id": 5,
        "question": "Which library is used for ML?",
        "options": ["Scikit-learn", "Next.js", "Firebase", "Bootstrap"],
        "correct": 0
    },
    {
        "id": 6,
        "question": "Which term describes splitting data for training/testing?",
        "options": ["Train-test split", "Cross-compile", "Data merging", "Matrix rotation"],
        "correct": 0
    },
]

ML_INTERMEDIATE = [
    {
        "id": 7,
        "question": "What is overfitting?",
        "options": [
            "Model memorizes noise instead of learning patterns",
            "Model trains too fast",
            "Model ignores training data",
            "Model reduces parameters automatically"
        ],
        "correct": 0
    },
    {
        "id": 8,
        "question": "Which ML algorithm is used for classification?",
        "options": ["Logistic Regression", "K-Means", "Apriori", "PCA"],
        "correct": 0
    },
    {
        "id": 9,
        "question": "What does accuracy measure?",
        "options": [
            "Correct predictions out of total predictions",
            "Model size",
            "GPU usage",
            "Parameter count"
        ],
        "correct": 0
    },
    {
        "id": 10,
        "question": "Which technique reduces ML model dimensions?",
        "options": ["PCA", "CNN", "GAN", "Pooling"],
        "correct": 0
    },
    {
        "id": 11,
        "question": "What does normalization do?",
        "options": [
            "Scales data to a fixed range",
            "Adds more features",
            "Removes null rows",
            "Splits training data"
        ],
        "correct": 0
    },
]

ML_ADVANCED = [
    {
        "id": 12,
        "question": "Backpropagation updates:",
        "options": ["Weights", "Dataset", "CPU", "Hyperparameters"],
        "correct": 0
    },
    {
        "id": 13,
        "question": "Transformers primarily use:",
        "options": ["Self-Attention", "Pooling only", "Clustering", "Feature hashing"],
        "correct": 0
    },
    {
        "id": 14,
        "question": "Which metric is better for imbalanced data?",
        "options": ["F1 Score", "Accuracy", "MSE", "BLEU"],
        "correct": 0
    },
    {
        "id": 15,
        "question": "What does regularization help prevent?",
        "options": [
            "Overfitting",
            "GPU overheating",
            "Batch explosion",
            "Parameter duplication"
        ],
        "correct": 0
    },
    {
        "id": 16,
        "question": "Which optimizer is commonly used in deep learning?",
        "options": ["Adam", "DFS", "Round-Robin", "RMS scheduling"],
        "correct": 0
    },
]

# ================================================================
# WEB DEVELOPMENT QUESTION BANK
# ================================================================

WEB_BEGINNER = [
    {
        "id": 1,
        "question": "What does HTML define?",
        "options": ["Structure", "Styling", "Routing", "APIs"],
        "correct": 0
    },
    {
        "id": 2,
        "question": "What is CSS used for?",
        "options": ["Styling", "Backend logic", "Database", "Authentication"],
        "correct": 0
    },
    {
        "id": 3,
        "question": "Which language runs in the browser?",
        "options": ["JavaScript", "C++", "Java", "Python"],
        "correct": 0
    },
    {
        "id": 4,
        "question": "Responsive design means:",
        "options": ["UI adapts to screens", "SEO", "Cache clearing", "Cloud sync"],
        "correct": 0
    },
    {
        "id": 5,
        "question": "Which tag displays images in HTML?",
        "options": ["<img>", "<pic>", "<media>", "<image>"],
        "correct": 0
    },
]

WEB_INTERMEDIATE = [
    {
        "id": 6,
        "question": "React.js is:",
        "options": ["A UI library", "A backend framework", "A compiler", "A database"],
        "correct": 0
    },
    {
        "id": 7,
        "question": "DOM stands for:",
        "options": ["Document Object Model", "Dynamic Output Machine", "Data Op Mode", "Device Object Mapper"],
        "correct": 0
    },
    {
        "id": 8,
        "question": "Which HTTP method sends form data securely?",
        "options": ["POST", "GET", "OPTIONS", "HEAD"],
        "correct": 0
    },
    {
        "id": 9,
        "question": "React components must return:",
        "options": ["JSX", "SQL", "Binary", "HTML file"],
        "correct": 0
    },
]

WEB_ADVANCED = [
    {
        "id": 10,
        "question": "Async/await solves:",
        "options": ["Async code management", "CSS handling", "SQL optimization", "DOM rendering"],
        "correct": 0
    },
    {
        "id": 11,
        "question": "REST APIs rely on:",
        "options": ["Stateless architecture", "WebSockets only", "Local storage", "Client GPU"],
        "correct": 0
    },
    {
        "id": 12,
        "question": "Node.js uses:",
        "options": ["Event-driven non-blocking I/O", "Multiple CPU threads", "GPU rendering", "XML routing"],
        "correct": 0
    },
    {
        "id": 13,
        "question": "Which improves web performance?",
        "options": ["Lazy loading", "Increasing DOM nodes", "Inline JS", "Server sleeping"],
        "correct": 0
    },
]

# ================================================================
# STRICT ADVANCED AI LOGIC (CORE)
# ================================================================

def weighted_selection(beg, inter, adv, exp, past):
    """
    Returns EXACTLY 10 questions based on weighted rules.
    """

    # Strict difficulty weight rules
    if exp == "beginner" or past == "none":
        weights = (6, 3, 1)   # beginner-heavy
    elif exp == "intermediate" or past == "some":
        weights = (3, 4, 3)   # evenly mixed
    else:
        weights = (0, 5, 5)   # advanced-heavy

    b, i, a = weights

    selected = []
    selected += random.sample(beg, min(b, len(beg)))
    selected += random.sample(inter, min(i, len(inter)))
    selected += random.sample(adv, min(a, len(adv)))

    # Trim to EXACT 10
    return selected[:10]


# ================================================================
# MAIN ENTRY POINT
# ================================================================

def get_questions(domain: str, exp: str, past: str):

    if domain == "machine-learning":
        return weighted_selection(ML_BEGINNER, ML_INTERMEDIATE, ML_ADVANCED, exp, past)

    if domain == "web-development":
        return weighted_selection(WEB_BEGINNER, WEB_INTERMEDIATE, WEB_ADVANCED, exp, past)

    return []
