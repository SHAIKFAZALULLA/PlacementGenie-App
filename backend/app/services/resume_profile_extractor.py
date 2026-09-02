from __future__ import annotations

import re
from dataclasses import dataclass
from typing import Optional


@dataclass(frozen=True)
class ExtractedProfile:
    """
    Structured candidate information extracted directly from
    resume text.

    None means the information was not reliably detected.
    The extractor never invents missing information.
    """

    full_name: Optional[str]
    email: Optional[str]
    phone: Optional[str]
    location: Optional[str]

    college: Optional[str]
    degree: Optional[str]
    specialization: Optional[str]
    graduation_year: Optional[int]

    linkedin_url: Optional[str]
    github_url: Optional[str]
    portfolio_url: Optional[str]

    headline: Optional[str]
    bio: Optional[str]


class ResumeProfileExtractor:
    """
    Deterministic resume profile extractor.

    The extractor intentionally uses rules and regular expressions
    instead of an LLM for information that can be reliably extracted
    using deterministic techniques.

    This makes the result:
    - reproducible
    - testable
    - explainable
    - inexpensive
    """

    EMAIL_PATTERN = re.compile(
        r"\b[A-Za-z0-9._%+-]+"
        r"@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b",
        re.IGNORECASE,
    )

    PHONE_PATTERN = re.compile(
        r"(?<!\d)"
        r"(?:\+?\d{1,3}[\s.-]?)?"
        r"(?:\(?\d{2,5}\)?[\s.-]?)?"
        r"\d{3,5}[\s.-]?\d{3,5}"
        r"(?!\d)"
    )

    LINKEDIN_PATTERN = re.compile(
        r"(?:https?://)?"
        r"(?:www\.)?"
        r"linkedin\.com/in/"
        r"[A-Za-z0-9._%-]+",
        re.IGNORECASE,
    )

    GITHUB_PATTERN = re.compile(
        r"(?:https?://)?"
        r"(?:www\.)?"
        r"github\.com/"
        r"[A-Za-z0-9._-]+",
        re.IGNORECASE,
    )

    URL_PATTERN = re.compile(
        r"https?://[^\s<>()]+",
        re.IGNORECASE,
    )

    YEAR_PATTERN = re.compile(
        r"\b(?:19|20)\d{2}\b"
    )

    YEAR_RANGE_PATTERN = re.compile(
        r"\b((?:19|20)\d{2})"
        r"\s*(?:-|–|—|to|until)\s*"
        r"((?:19|20)\d{2}|present|current)\b",
        re.IGNORECASE,
    )

    DEGREE_PATTERNS = (
        (
            re.compile(
                r"\bB\.?\s*Tech(?:nology)?\.?\b",
                re.IGNORECASE,
            ),
            "B.Tech",
        ),
        (
            re.compile(
                r"\bB\.?\s*E\.?\b",
                re.IGNORECASE,
            ),
            "B.E.",
        ),
        (
            re.compile(
                r"\bB\.?\s*Sc\.?\b",
                re.IGNORECASE,
            ),
            "B.Sc.",
        ),
        (
            re.compile(
                r"\bB\.?\s*CA\b",
                re.IGNORECASE,
            ),
            "BCA",
        ),
        (
            re.compile(
                r"\bB\.?\s*Com\.?\b",
                re.IGNORECASE,
            ),
            "B.Com",
        ),
        (
            re.compile(
                r"\bM\.?\s*Tech(?:nology)?\.?\b",
                re.IGNORECASE,
            ),
            "M.Tech",
        ),
        (
            re.compile(
                r"\bM\.?\s*E\.?\b",
                re.IGNORECASE,
            ),
            "M.E.",
        ),
        (
            re.compile(
                r"\bM\.?\s*Sc\.?\b",
                re.IGNORECASE,
            ),
            "M.Sc.",
        ),
        (
            re.compile(
                r"\bM\.?\s*CA\b",
                re.IGNORECASE,
            ),
            "MCA",
        ),
        (
            re.compile(
                r"\bM\.?\s*BA\b",
                re.IGNORECASE,
            ),
            "MBA",
        ),
        (
            re.compile(
                r"\bPh\.?\s*D\.?\b",
                re.IGNORECASE,
            ),
            "Ph.D.",
        ),
    )

    EDUCATION_HEADINGS = {
        "education",
        "academic background",
        "educational background",
        "academic qualifications",
        "qualifications",
    }

    SUMMARY_HEADINGS = {
        "summary",
        "professional summary",
        "profile",
        "career objective",
        "objective",
        "about me",
    }

    LOCATION_LABELS = (
        "location",
        "address",
        "based in",
        "residence",
    )

    def extract(
        self,
        text: str,
    ) -> ExtractedProfile:
        normalized_text = self._normalize_text(text)

        if not normalized_text:
            return ExtractedProfile(
                full_name=None,
                email=None,
                phone=None,
                location=None,
                college=None,
                degree=None,
                specialization=None,
                graduation_year=None,
                linkedin_url=None,
                github_url=None,
                portfolio_url=None,
                headline=None,
                bio=None,
            )

        lines = self._clean_lines(normalized_text)

        return ExtractedProfile(
            full_name=self._extract_full_name(lines),
            email=self._extract_email(normalized_text),
            phone=self._extract_phone(normalized_text),
            location=self._extract_location(lines),
            college=self._extract_college(lines),
            degree=self._extract_degree(normalized_text),
            specialization=self._extract_specialization(lines),
            graduation_year=self._extract_graduation_year(
                normalized_text
            ),
            linkedin_url=self._extract_linkedin(
                normalized_text
            ),
            github_url=self._extract_github(
                normalized_text
            ),
            portfolio_url=self._extract_portfolio(
                normalized_text
            ),
            headline=self._extract_headline(lines),
            bio=self._extract_bio(lines),
        )

    @staticmethod
    def _normalize_text(text: str) -> str:
        text = text.replace("\r\n", "\n")
        text = text.replace("\r", "\n")

        text = re.sub(
            r"[ \t]+",
            " ",
            text,
        )

        text = re.sub(
            r"\n{3,}",
            "\n\n",
            text,
        )

        return text.strip()

    @staticmethod
    def _clean_lines(text: str) -> list[str]:
        lines: list[str] = []

        for line in text.splitlines():
            cleaned = line.strip()

            if cleaned:
                lines.append(cleaned)

        return lines

    def _extract_email(
        self,
        text: str,
    ) -> Optional[str]:
        match = self.EMAIL_PATTERN.search(text)

        if not match:
            return None

        return match.group(0).strip().lower()

    def _extract_phone(
        self,
        text: str,
    ) -> Optional[str]:
        for match in self.PHONE_PATTERN.finditer(text):
            candidate = match.group(0).strip()

            digits = re.sub(
                r"\D",
                "",
                candidate,
            )

            # Reject numbers that are clearly too short.
            if len(digits) < 10:
                continue

            # Reject suspiciously long numeric sequences.
            if len(digits) > 15:
                continue

            # Avoid interpreting a year as a phone number.
            if re.fullmatch(
                r"(?:19|20)\d{2}",
                digits,
            ):
                continue

            return candidate

        return None

    def _extract_linkedin(
        self,
        text: str,
    ) -> Optional[str]:
        match = self.LINKEDIN_PATTERN.search(text)

        if not match:
            return None

        return self._normalize_url(
            match.group(0)
        )

    def _extract_github(
        self,
        text: str,
    ) -> Optional[str]:
        match = self.GITHUB_PATTERN.search(text)

        if not match:
            return None

        return self._normalize_url(
            match.group(0)
        )

    def _extract_portfolio(
        self,
        text: str,
    ) -> Optional[str]:
        urls = self.URL_PATTERN.findall(text)

        for url in urls:
            normalized = url.rstrip(
                ".,;:)]}"
            )

            lower = normalized.lower()

            if "linkedin.com" in lower:
                continue

            if "github.com" in lower:
                continue

            return normalized

        return None

    @staticmethod
    def _normalize_url(url: str) -> str:
        url = url.strip()

        if not url.lower().startswith(
            ("http://", "https://")
        ):
            return f"https://{url}"

        return url

    def _extract_full_name(
        self,
        lines: list[str],
    ) -> Optional[str]:
        if not lines:
            return None

        for line in lines[:5]:
            candidate = line.strip()

            if self._looks_like_heading(candidate):
                continue

            if self.EMAIL_PATTERN.search(candidate):
                continue

            if self.LINKEDIN_PATTERN.search(candidate):
                continue

            if self.GITHUB_PATTERN.search(candidate):
                continue

            if self.URL_PATTERN.search(candidate):
                continue

            if self._contains_phone(candidate):
                continue

            if len(candidate) < 3:
                continue

            if len(candidate) > 80:
                continue

            words = candidate.split()

            if not 2 <= len(words) <= 5:
                continue

            if not all(
                re.fullmatch(
                    r"[A-Za-z][A-Za-z.'-]*",
                    word,
                )
                for word in words
            ):
                continue

            return candidate

        return None

    def _extract_location(
        self,
        lines: list[str],
    ) -> Optional[str]:
        for index, line in enumerate(lines):
            lower = line.lower()

            for label in self.LOCATION_LABELS:
                if lower.startswith(label):
                    value = line[
                        len(label):
                    ].strip(" :-")

                    if self._valid_location(value):
                        return value

            if "india" in lower:
                candidate = line.strip()

                if (
                    len(candidate) <= 120
                    and not self.EMAIL_PATTERN.search(
                        candidate
                    )
                ):
                    return candidate

        return None

    @staticmethod
    def _valid_location(
        value: str,
    ) -> bool:
        if not value:
            return False

        if len(value) > 150:
            return False

        return True

    def _extract_college(
        self,
        lines: list[str],
    ) -> Optional[str]:
        education_index = self._find_section_index(
            lines,
            self.EDUCATION_HEADINGS,
        )

        if education_index is None:
            return None

        section_lines = self._section_content(
            lines,
            education_index,
        )

        institution_keywords = (
            "university",
            "college",
            "institute",
            "school",
            "academy",
        )

        for line in section_lines:
            lower = line.lower()

            if any(
                keyword in lower
                for keyword in institution_keywords
            ):
                if len(line) <= 200:
                    return line.strip()

        return None

    def _extract_degree(
        self,
        text: str,
    ) -> Optional[str]:
        for pattern, canonical_degree in self.DEGREE_PATTERNS:
            if pattern.search(text):
                return canonical_degree

        return None

    def _extract_specialization(
        self,
        lines: list[str],
    ) -> Optional[str]:
        education_index = self._find_section_index(
            lines,
            self.EDUCATION_HEADINGS,
        )

        if education_index is None:
            return None

        section_lines = self._section_content(
            lines,
            education_index,
        )

        specialization_patterns = (
            re.compile(
                r"\b(?:major|specialization|specialisation)"
                r"\s*[:\-]\s*(.+)",
                re.IGNORECASE,
            ),
            re.compile(
                r"\bin\s+"
                r"([A-Za-z][A-Za-z &/.-]{2,80})"
                r"(?:\s*\(|,|\s+\d{4}|$)",
                re.IGNORECASE,
            ),
        )

        for line in section_lines:
            for pattern in specialization_patterns:
                match = pattern.search(line)

                if not match:
                    continue

                value = match.group(1).strip(
                    " .,-"
                )

                if 2 <= len(value) <= 150:
                    return value

        return None

    def _extract_graduation_year(
        self,
        text: str,
    ) -> Optional[int]:
        ranges = list(
            self.YEAR_RANGE_PATTERN.finditer(text)
        )

        if ranges:
            years: list[int] = []

            for match in ranges:
                start = int(match.group(1))
                end_value = match.group(2)

                if end_value.isdigit():
                    end = int(end_value)
                    years.append(end)
                else:
                    years.append(start)

            if years:
                return max(years)

        years = [
            int(value)
            for value in self.YEAR_PATTERN.findall(text)
        ]

        if not years:
            return None

        current_year = 2100

        valid_years = [
            year
            for year in years
            if 1950 <= year <= current_year
        ]

        if not valid_years:
            return None

        return max(valid_years)

    def _extract_headline(
        self,
        lines: list[str],
    ) -> Optional[str]:
        if not lines:
            return None

        name = self._extract_full_name(lines)

        for index, line in enumerate(lines[:8]):
            if name and line == name:
                continue

            if self._looks_like_heading(line):
                continue

            if self.EMAIL_PATTERN.search(line):
                continue

            if self.URL_PATTERN.search(line):
                continue

            if self._contains_phone(line):
                continue

            if 5 <= len(line) <= 150:
                words = line.split()

                if 2 <= len(words) <= 15:
                    return line

        return None

    def _extract_bio(
        self,
        lines: list[str],
    ) -> Optional[str]:
        summary_index = self._find_section_index(
            lines,
            self.SUMMARY_HEADINGS,
        )

        if summary_index is None:
            return None

        section_lines = self._section_content(
            lines,
            summary_index,
        )

        if not section_lines:
            return None

        bio = " ".join(section_lines).strip()

        if len(bio) > 2000:
            bio = bio[:2000].rstrip()

        return bio or None

    @staticmethod
    def _contains_phone(
        value: str,
    ) -> bool:
        digits = re.sub(
            r"\D",
            "",
            value,
        )

        return 10 <= len(digits) <= 15

    @staticmethod
    def _looks_like_heading(
        value: str,
    ) -> bool:
        normalized = value.strip().lower()

        headings = {
            "resume",
            "curriculum vitae",
            "cv",
            "contact",
            "education",
            "experience",
            "work experience",
            "skills",
            "technical skills",
            "projects",
            "certifications",
            "achievements",
            "summary",
            "profile",
            "objective",
            "career objective",
            "professional summary",
        }

        return normalized in headings

    @staticmethod
    def _normalize_heading(
        value: str,
    ) -> str:
        value = value.lower().strip()

        value = re.sub(
            r"[:\-|]+$",
            "",
            value,
        )

        value = re.sub(
            r"\s+",
            " ",
            value,
        )

        return value.strip()

    def _find_section_index(
        self,
        lines: list[str],
        headings: set[str],
    ) -> Optional[int]:
        normalized_headings = {
            self._normalize_heading(
                heading
            )
            for heading in headings
        }

        for index, line in enumerate(lines):
            normalized = self._normalize_heading(
                line
            )

            if normalized in normalized_headings:
                return index

        return None

    def _section_content(
        self,
        lines: list[str],
        section_index: int,
    ) -> list[str]:
        content: list[str] = []

        for line in lines[section_index + 1:]:
            normalized = self._normalize_heading(
                line
            )

            if self._looks_like_heading(
                normalized
            ):
                break

            known_heading = normalized in {
                "education",
                "academic background",
                "educational background",
                "academic qualifications",
                "qualifications",
                "experience",
                "work experience",
                "professional experience",
                "employment",
                "skills",
                "technical skills",
                "projects",
                "personal projects",
                "academic projects",
                "certifications",
                "certificates",
                "achievements",
                "summary",
                "professional summary",
                "profile",
                "career objective",
                "objective",
                "about me",
            }

            if known_heading:
                break

            content.append(line)

        return content


_extractor: ResumeProfileExtractor | None = None


def get_resume_profile_extractor() -> ResumeProfileExtractor:
    global _extractor

    if _extractor is None:
        _extractor = ResumeProfileExtractor()

    return _extractor


def extract_resume_profile(
    text: str,
) -> ExtractedProfile:
    extractor = get_resume_profile_extractor()

    return extractor.extract(text)