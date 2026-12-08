# Example phrases per topic; embedded once at startup.
TOPIC_EXAMPLES: dict[str, list[str]] = {
    "programming": [
        "java programming language", "python tutorial", "how to write code",
        "javascript framework", "software development", "compiler and syntax",
        "rust ownership and borrowing", "golang concurrency",
    ],
    "ai": [
        "artificial intelligence", "machine learning model", "neural networks",
        "large language models", "deep learning training", "computer vision",
    ],
    "technology": [
        "latest gadgets", "cloud computing", "cybersecurity", "smartphones",
        "computer hardware", "internet and networking", "databases",
    ],
    "health": [
        "symptoms of a disease", "healthy diet and nutrition", "mental health",
        "medicine and treatment", "fitness and exercise", "vaccines",
    ],
    "education": [
        "university admission", "online courses", "study tips for exams",
        "school curriculum", "scholarships", "learning mathematics",
    ],
}

# Topic -> database sector (matches the README).
SECTOR_MAP: dict[str, str] = {
    "programming": "technology",
    "ai": "technology",
    "technology": "technology",
    "health": "health",
    "education": "general",
}
DEFAULT_SECTOR = "general"

# Curated starting domains for known topics.
CURATED_DOMAINS: dict[str, list[str]] = {
    "programming": ["developer.mozilla.org", "docs.python.org", "stackoverflow.com",
                    "geeksforgeeks.org", "w3schools.com", "oracle.com"],
    "ai": ["arxiv.org", "huggingface.co", "ai.googleblog.com",
           "openai.com", "deeplearning.ai", "pytorch.org"],
    "technology": ["techcrunch.com", "wired.com", "arstechnica.com",
                   "theverge.com", "zdnet.com"],
    "education": ["khanacademy.org", "coursera.org", "edx.org",
                  "mit.edu", "britannica.com"],
    "health": ["who.int", "nih.gov", "mayoclinic.org",
               "cdc.gov", "medlineplus.gov"],
}
