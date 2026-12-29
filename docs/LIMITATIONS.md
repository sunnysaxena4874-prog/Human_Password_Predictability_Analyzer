# Known limitations
- All bundled data is synthetic; no research conclusions follow.
- Privacy filtering is heuristic. Saved data tier for dashboard uploads defaults to "approved".
- Language detection is script-based; Hinglish reads as English. spaCy and NLTK are not used.
- Model versions are not pinned. Themes are not a trained classifier.
- Only language cohort is controlled as a confounder. No real external validation.
- Report semantic results use the bundled descriptions, not your uploaded text.

# Future work
Pin model versions, label a public-domain corpus, add ethics-approved survey data,
group cross-validation by source.
