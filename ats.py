import re


def extract_keywords(text: str):
    """
    Extracts important keywords from text.
    """

    words = re.findall(r"[A-Za-z+#.]+", text)

    return set(word.lower() for word in words)


def calculate_ats_score(
    resume_text: str,
    job_description: str
):
    """
    Calculates ATS keyword match percentage.
    """

    resume_keywords = extract_keywords(
        resume_text
    )

    jd_keywords = extract_keywords(
        job_description
    )

    matched = resume_keywords.intersection(
        jd_keywords
    )

    if len(jd_keywords) == 0:
        return 0, [], []

    score = (
        len(matched)
        / len(jd_keywords)
    ) * 100

    missing = jd_keywords - resume_keywords

    return (
        round(score, 2),
        sorted(matched),
        sorted(missing)
    )