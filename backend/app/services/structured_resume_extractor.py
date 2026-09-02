from __future__ import annotations

import re
from dataclasses import dataclass


@dataclass(frozen=True)
class EducationEntry:
    institution: str
    degree: str | None
    field_of_study: str | None
    start_year: int | None
    end_year: int | None
    grade: str | None
    description: str | None
    evidence_text: str


@dataclass(frozen=True)
class ExperienceEntry:
    company: str
    role: str | None
    location: str | None
    start_date: str | None
    end_date: str | None
    description: str | None
    evidence_text: str


@dataclass(frozen=True)
class ProjectEntry:
    name: str
    description: str | None
    technologies: list[str]
    project_url: str | None
    start_date: str | None
    end_date: str | None
    evidence_text: str


@dataclass(frozen=True)
class StructuredResume:
    education: list[EducationEntry]
    experience: list[ExperienceEntry]
    projects: list[ProjectEntry]


class StructuredResumeExtractor:
    """
    Conservative and deterministic resume structure extractor.

    The extractor does not invent information.

    It extracts:
        - Education
        - Work experience
        - Projects
        - Technologies used in projects

    Unknown or ambiguous information is represented as None.

    This module contains no database code and can therefore be
    tested independently.
    """

    # ------------------------------------------------------------------
    # Section headings
    # ------------------------------------------------------------------

    EDUCATION_HEADINGS = {
        "education",
        "academic background",
        "educational background",
        "academic qualifications",
        "qualifications",
    }

    EXPERIENCE_HEADINGS = {
        "experience",
        "work experience",
        "professional experience",
        "employment",
        "internship",
        "internships",
    }

    PROJECT_HEADINGS = {
        "projects",
        "personal projects",
        "academic projects",
        "key projects",
        "project experience",
    }

    OTHER_HEADINGS = {
        "summary",
        "professional summary",
        "profile",
        "objective",
        "career objective",
        "skills",
        "technical skills",
        "certifications",
        "certificates",
        "achievements",
        "contact",
        "languages",
        "interests",
        "hobbies",
        "references",
    }

    # ------------------------------------------------------------------
    # Regular expressions
    # ------------------------------------------------------------------

    DEGREE_PATTERN = re.compile(
        r"\b("
        r"B\.?\s*Tech(?:nology)?\.?"
        r"|B\.?\s*E\.?"
        r"|B\.?\s*Sc\.?"
        r"|B\.?\s*CA"
        r"|B\.?\s*Com\.?"
        r"|M\.?\s*Tech(?:nology)?\.?"
        r"|M\.?\s*E\.?"
        r"|M\.?\s*Sc\.?"
        r"|M\.?\s*CA"
        r"|M\.?\s*BA"
        r"|Ph\.?\s*D\.?"
        r")\b",
        re.IGNORECASE,
    )

    YEAR_PATTERN = re.compile(
        r"\b((?:19|20)\d{2})\b"
    )

    DATE_RANGE_PATTERN = re.compile(
        r"\b("
        r"(?:Jan(?:uary)?|Feb(?:ruary)?|Mar(?:ch)?|"
        r"Apr(?:il)?|May|Jun(?:e)?|Jul(?:y)?|"
        r"Aug(?:ust)?|Sep(?:tember)?|Oct(?:ober)?|"
        r"Nov(?:ember)?|Dec(?:ember)?)"
        r"\s+(?:19|20)\d{2}"
        r"|(?:19|20)\d{2}"
        r")"
        r"\s*(?:-|–|—|to|until)\s*"
        r"("
        r"(?:Jan(?:uary)?|Feb(?:ruary)?|Mar(?:ch)?|"
        r"Apr(?:il)?|May|Jun(?:e)?|Jul(?:y)?|"
        r"Aug(?:ust)?|Sep(?:tember)?|Oct(?:ober)?|"
        r"Nov(?:ember)?|Dec(?:ember)?)"
        r"\s+(?:19|20)\d{2}"
        r"|(?:19|20)\d{2}"
        r"|Present|Current"
        r")",
        re.IGNORECASE,
    )

    URL_PATTERN = re.compile(
        r"https?://[^\s<>()]+",
        re.IGNORECASE,
    )

    # ------------------------------------------------------------------
    # Technology patterns
    #
    # IMPORTANT:
    # These use token boundaries so that "C" does not match:
    #
    #     assistant
    #     academic
    #     backend
    #
    # ------------------------------------------------------------------

    TECHNOLOGY_PATTERNS: tuple[
        tuple[str, re.Pattern[str]]
    ] = (
        (
            "Python",
            re.compile(
                r"(?<![A-Za-z0-9_])python(?![A-Za-z0-9_])",
                re.IGNORECASE,
            ),
        ),
        (
            "Java",
            re.compile(
                r"(?<![A-Za-z0-9_])java(?![A-Za-z0-9_])",
                re.IGNORECASE,
            ),
        ),
        (
            "JavaScript",
            re.compile(
                r"(?<![A-Za-z0-9_])javascript(?![A-Za-z0-9_])",
                re.IGNORECASE,
            ),
        ),
        (
            "TypeScript",
            re.compile(
                r"(?<![A-Za-z0-9_])typescript(?![A-Za-z0-9_])",
                re.IGNORECASE,
            ),
        ),
        (
            "C",
            re.compile(
                r"(?<![A-Za-z0-9_])C(?![A-Za-z0-9_])"
            ),
        ),
        (
            "C++",
            re.compile(
                r"(?<![A-Za-z0-9_])C\+\+(?![A-Za-z0-9_])",
                re.IGNORECASE,
            ),
        ),
        (
            "C#",
            re.compile(
                r"(?<![A-Za-z0-9_])C#(?![A-Za-z0-9_])",
                re.IGNORECASE,
            ),
        ),
        (
            "Go",
            re.compile(
                r"(?<![A-Za-z0-9_])Go(?![A-Za-z0-9_])"
            ),
        ),
        (
            "Rust",
            re.compile(
                r"(?<![A-Za-z0-9_])Rust(?![A-Za-z0-9_])",
                re.IGNORECASE,
            ),
        ),
        (
            "FastAPI",
            re.compile(
                r"(?<![A-Za-z0-9_])FastAPI(?![A-Za-z0-9_])",
                re.IGNORECASE,
            ),
        ),
        (
            "Django",
            re.compile(
                r"(?<![A-Za-z0-9_])Django(?![A-Za-z0-9_])",
                re.IGNORECASE,
            ),
        ),
        (
            "Flask",
            re.compile(
                r"(?<![A-Za-z0-9_])Flask(?![A-Za-z0-9_])",
                re.IGNORECASE,
            ),
        ),
        (
            "React",
            re.compile(
                r"(?<![A-Za-z0-9_])React(?![A-Za-z0-9_])",
                re.IGNORECASE,
            ),
        ),
        (
            "Angular",
            re.compile(
                r"(?<![A-Za-z0-9_])Angular(?![A-Za-z0-9_])",
                re.IGNORECASE,
            ),
        ),
        (
            "Vue.js",
            re.compile(
                r"(?<![A-Za-z0-9_])Vue(?:\.js)?(?![A-Za-z0-9_])",
                re.IGNORECASE,
            ),
        ),
        (
            "Node.js",
            re.compile(
                r"(?<![A-Za-z0-9_])Node(?:\.js)?(?![A-Za-z0-9_])",
                re.IGNORECASE,
            ),
        ),
        (
            "PostgreSQL",
            re.compile(
                r"(?<![A-Za-z0-9_])PostgreSQL(?![A-Za-z0-9_])",
                re.IGNORECASE,
            ),
        ),
        (
            "MySQL",
            re.compile(
                r"(?<![A-Za-z0-9_])MySQL(?![A-Za-z0-9_])",
                re.IGNORECASE,
            ),
        ),
        (
            "MongoDB",
            re.compile(
                r"(?<![A-Za-z0-9_])MongoDB(?![A-Za-z0-9_])",
                re.IGNORECASE,
            ),
        ),
        (
            "Redis",
            re.compile(
                r"(?<![A-Za-z0-9_])Redis(?![A-Za-z0-9_])",
                re.IGNORECASE,
            ),
        ),
        (
            "Docker",
            re.compile(
                r"(?<![A-Za-z0-9_])Docker(?![A-Za-z0-9_])",
                re.IGNORECASE,
            ),
        ),
        (
            "Kubernetes",
            re.compile(
                r"(?<![A-Za-z0-9_])Kubernetes(?![A-Za-z0-9_])",
                re.IGNORECASE,
            ),
        ),
        (
            "AWS",
            re.compile(
                r"(?<![A-Za-z0-9_])AWS(?![A-Za-z0-9_])",
                re.IGNORECASE,
            ),
        ),
        (
            "Azure",
            re.compile(
                r"(?<![A-Za-z0-9_])Azure(?![A-Za-z0-9_])",
                re.IGNORECASE,
            ),
        ),
        (
            "Git",
            re.compile(
                r"(?<![A-Za-z0-9_])Git(?![A-Za-z0-9_])",
                re.IGNORECASE,
            ),
        ),
        (
            "GitHub",
            re.compile(
                r"(?<![A-Za-z0-9_])GitHub(?![A-Za-z0-9_])",
                re.IGNORECASE,
            ),
        ),
        (
            "TensorFlow",
            re.compile(
                r"(?<![A-Za-z0-9_])TensorFlow(?![A-Za-z0-9_])",
                re.IGNORECASE,
            ),
        ),
        (
            "PyTorch",
            re.compile(
                r"(?<![A-Za-z0-9_])PyTorch(?![A-Za-z0-9_])",
                re.IGNORECASE,
            ),
        ),
        (
            "scikit-learn",
            re.compile(
                r"(?<![A-Za-z0-9_])scikit[- ]learn(?![A-Za-z0-9_])",
                re.IGNORECASE,
            ),
        ),
        (
            "Pandas",
            re.compile(
                r"(?<![A-Za-z0-9_])Pandas(?![A-Za-z0-9_])",
                re.IGNORECASE,
            ),
        ),
        (
            "NumPy",
            re.compile(
                r"(?<![A-Za-z0-9_])NumPy(?![A-Za-z0-9_])",
                re.IGNORECASE,
            ),
        ),
    )

    # ------------------------------------------------------------------
    # Main entry point
    # ------------------------------------------------------------------

    def extract(
        self,
        text: str,
    ) -> StructuredResume:
        lines = self._clean_lines(text)

        return StructuredResume(
            education=self._extract_education(lines),
            experience=self._extract_experience(lines),
            projects=self._extract_projects(lines),
        )

    # ==================================================================
    # GENERAL HELPERS
    # ==================================================================

    @staticmethod
    def _clean_lines(
        text: str,
    ) -> list[str]:
        text = text.replace(
            "\r\n",
            "\n",
        )

        text = text.replace(
            "\r",
            "\n",
        )

        result: list[str] = []

        for line in text.splitlines():
            cleaned = re.sub(
                r"[ \t]+",
                " ",
                line,
            ).strip()

            if cleaned:
                result.append(cleaned)

        return result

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

    def _all_headings(self) -> set[str]:
        return {
            self._normalize_heading(item)
            for item in (
                self.EDUCATION_HEADINGS
                | self.EXPERIENCE_HEADINGS
                | self.PROJECT_HEADINGS
                | self.OTHER_HEADINGS
            )
        }

    def _find_section(
        self,
        lines: list[str],
        headings: set[str],
    ) -> list[str]:
        normalized_headings = {
            self._normalize_heading(item)
            for item in headings
        }

        all_headings = self._all_headings()

        start: int | None = None

        for index, line in enumerate(lines):
            normalized = self._normalize_heading(
                line
            )

            if normalized in normalized_headings:
                start = index + 1
                break

        if start is None:
            return []

        result: list[str] = []

        for line in lines[start:]:
            normalized = self._normalize_heading(
                line
            )

            if normalized in all_headings:
                break

            result.append(line)

        return result

    # ==================================================================
    # EDUCATION
    # ==================================================================

    def _extract_education(
        self,
        lines: list[str],
    ) -> list[EducationEntry]:
        section = self._find_section(
            lines,
            self.EDUCATION_HEADINGS,
        )

        if not section:
            return []

        blocks = self._split_education_blocks(
            section
        )

        entries: list[EducationEntry] = []

        for block in blocks:
            entry = self._parse_education_block(
                block
            )

            if entry is not None:
                entries.append(entry)

        return entries

    def _split_education_blocks(
        self,
        lines: list[str],
    ) -> list[list[str]]:
        """
        A degree line begins a new education record.

        Example:

            B.Tech in Computer Science
            ABC University
            2023 - 2027

            M.Tech in AI
            XYZ University
            2027 - 2029

        produces two blocks.
        """

        blocks: list[list[str]] = []
        current: list[str] = []

        for line in lines:
            is_degree = bool(
                self.DEGREE_PATTERN.search(line)
            )

            if (
                is_degree
                and current
            ):
                blocks.append(current)
                current = []

            current.append(line)

        if current:
            blocks.append(current)

        return blocks

    def _parse_education_block(
        self,
        block: list[str],
    ) -> EducationEntry | None:
        evidence = "\n".join(block).strip()

        if not evidence:
            return None

        degree_match = self.DEGREE_PATTERN.search(
            evidence
        )

        degree = (
            degree_match.group(1).strip()
            if degree_match
            else None
        )

        years = [
            int(year)
            for year in self.YEAR_PATTERN.findall(
                evidence
            )
        ]

        start_year: int | None = None
        end_year: int | None = None

        if len(years) >= 2:
            start_year = years[0]
            end_year = years[-1]
        elif len(years) == 1:
            end_year = years[0]

        institution = self._find_institution(
            block
        )

        if institution is None:
            return None

        field_of_study = self._extract_field(
            evidence,
            degree,
        )

        grade = self._extract_grade(
            evidence
        )

        description_lines = [
            line
            for line in block
            if line != institution
            and not self.DEGREE_PATTERN.search(
                line
            )
            and not self.YEAR_PATTERN.search(
                line
            )
            and not self._contains_grade(line)
        ]

        description = (
            " ".join(description_lines).strip()
            or None
        )

        return EducationEntry(
            institution=institution,
            degree=degree,
            field_of_study=field_of_study,
            start_year=start_year,
            end_year=end_year,
            grade=grade,
            description=description,
            evidence_text=evidence,
        )

    @staticmethod
    def _find_institution(
        block: list[str],
    ) -> str | None:
        institution_keywords = (
            "university",
            "college",
            "institute",
            "school",
        )

        for line in block:
            lower = line.lower()

            if any(
                keyword in lower
                for keyword in institution_keywords
            ):
                return line.strip()

        return None

    @staticmethod
    def _extract_field(
        evidence: str,
        degree: str | None,
    ) -> str | None:
        if not degree:
            return None

        match = re.search(
            re.escape(degree)
            + r"\s+(?:in|of)\s+"
            r"([A-Za-z][A-Za-z &/.-]{2,100})"
            r"(?=\s*$|\s+\d{4}|\s*,|\s*\(|\s+CGPA|\s+GPA)",
            evidence,
            re.IGNORECASE,
        )

        if match is None:
            return None

        value = match.group(1).strip(
            " .,;:-"
        )

        return value or None

    @staticmethod
    def _extract_grade(
        evidence: str,
    ) -> str | None:
        match = re.search(
            r"\b(?:CGPA|GPA|Percentage|Percent|Score)"
            r"\s*[:\-]?\s*"
            r"([0-9]+(?:\.[0-9]+)?%?)",
            evidence,
            re.IGNORECASE,
        )

        if match is None:
            return None

        return match.group(1)

    @staticmethod
    def _contains_grade(
        line: str,
    ) -> bool:
        return bool(
            re.search(
                r"\b(?:CGPA|GPA|Percentage|Percent|Score)"
                r"\s*[:\-]?\s*[0-9]",
                line,
                re.IGNORECASE,
            )
        )

    # ==================================================================
    # EXPERIENCE
    # ==================================================================

    def _extract_experience(
        self,
        lines: list[str],
    ) -> list[ExperienceEntry]:
        section = self._find_section(
            lines,
            self.EXPERIENCE_HEADINGS,
        )

        if not section:
            return []

        blocks = self._split_experience_blocks(
            section
        )

        entries: list[ExperienceEntry] = []

        for block in blocks:
            entry = self._parse_experience_block(
                block
            )

            if entry is not None:
                entries.append(entry)

        return entries

    def _split_experience_blocks(
        self,
        lines: list[str],
    ) -> list[list[str]]:
        """
        Split experience entries using date ranges.

        Conventional resume format:

            Role
            Company
            Date range
            Description...

            Next Role
            Next Company
            Date range
            Description...

        The date range belongs to the preceding role/company.
        """

        if not lines:
            return []

        date_positions = [
            index
            for index, line in enumerate(lines)
            if self.DATE_RANGE_PATTERN.search(line)
        ]

        if not date_positions:
            return [lines]

        blocks: list[list[str]] = []

        for position_index, date_position in enumerate(
            date_positions
        ):
            if position_index == 0:
                start = 0
            else:
                start = date_positions[
                    position_index - 1
                ] + 1

            if (
                position_index + 1
                < len(date_positions)
            ):
                end = date_positions[
                    position_index + 1
                ]
            else:
                end = len(lines)

            block = lines[start:end]

            if block:
                blocks.append(block)

        return blocks

    def _parse_experience_block(
        self,
        block: list[str],
    ) -> ExperienceEntry | None:
        evidence = "\n".join(block).strip()

        if not evidence:
            return None

        date_match = self.DATE_RANGE_PATTERN.search(
            evidence
        )

        start_date: str | None = None
        end_date: str | None = None

        if date_match is not None:
            start_date = date_match.group(1).strip()
            end_date = date_match.group(2).strip()

        date_index: int | None = None

        for index, line in enumerate(block):
            if self.DATE_RANGE_PATTERN.search(line):
                date_index = index
                break

        if date_index is None:
            header_lines = block[:2]
            description_lines = block[2:]
        else:
            header_lines = block[:date_index]
            description_lines = block[
                date_index + 1:
            ]

        header_lines = [
            line.strip()
            for line in header_lines
            if line.strip()
        ]

        if len(header_lines) < 2:
            return None

        role = header_lines[0]
        company = header_lines[1]

        description = (
            " ".join(description_lines).strip()
            or None
        )

        return ExperienceEntry(
            company=company,
            role=role,
            location=None,
            start_date=start_date,
            end_date=end_date,
            description=description,
            evidence_text=evidence,
        )

    # ==================================================================
    # PROJECTS
    # ==================================================================

    def _extract_projects(
        self,
        lines: list[str],
    ) -> list[ProjectEntry]:
        section = self._find_section(
            lines,
            self.PROJECT_HEADINGS,
        )

        if not section:
            return []

        blocks = self._split_project_blocks(
            section
        )

        entries: list[ProjectEntry] = []

        for block in blocks:
            entry = self._parse_project_block(
                block
            )

            if entry is not None:
                entries.append(entry)

        return entries

    def _split_project_blocks(
        self,
        lines: list[str],
    ) -> list[list[str]]:
        """
        Conservative project splitting.

        A typical project:

            PlacementGenie
            AI-powered career and placement assistant
            built using Python, FastAPI, PostgreSQL and React.

        is kept as ONE project.

        Ordinary prose is never promoted to a new project merely
        because it contains words such as "assistant", "system",
        or "platform".
        """

        if not lines:
            return []

        blocks: list[list[str]] = []
        current: list[str] = []

        for line in lines:
            if (
                current
                and self._is_strong_project_title(
                    line
                )
            ):
                blocks.append(current)
                current = []

            current.append(line)

        if current:
            blocks.append(current)

        return blocks

    @staticmethod
    def _is_strong_project_title(
        line: str,
    ) -> bool:
        """
        Identify only strongly recognizable project titles.

        Deliberately does NOT consider words such as:

            assistant
            system
            platform
            application

        sufficient by themselves, because those words frequently
        occur in normal descriptions.
        """

        stripped = line.strip()

        if not stripped:
            return False

        if len(stripped) > 80:
            return False

        # Normal sentences are descriptions.
        if stripped.endswith(
            (".", "!", "?")
        ):
            return False

        # Action/descriptive language indicates prose.
        if re.search(
            r"\b(?:built|developed|created|implemented|"
            r"designed|using|used|integrated|deployed|"
            r"developing|powered|based)\b",
            stripped,
            re.IGNORECASE,
        ):
            return False

        # URLs are not titles.
        if re.search(
            r"https?://",
            stripped,
            re.IGNORECASE,
        ):
            return False

        words = stripped.split()

        if not 1 <= len(words) <= 8:
            return False

        # A title should look like a title rather than a natural
        # language sentence.
        #
        # This catches examples such as:
        #
        #     PlacementGenie
        #     Smart Resume Analyzer
        #     Employee Management System
        #
        # while avoiding:
        #
        #     AI-powered career and placement assistant
        #
        # which is ordinary descriptive prose.
        title_like = all(
            (
                not word
                or not word[0].isalpha()
                or word[0].isupper()
            )
            for word in words
        )

        if title_like:
            return True

        # Explicit project-name suffixes are acceptable only when
        # the line otherwise looks title-like.
        suffix_match = re.search(
            r"\b(?:Tracker|Analyzer|Detector|Generator|"
            r"Dashboard|Portal|Website|Manager|System)\b",
            stripped,
        )

        if suffix_match is not None:
            return bool(
                stripped[0].isupper()
            )

        return False

    def _parse_project_block(
        self,
        block: list[str],
    ) -> ProjectEntry | None:
        evidence = "\n".join(block).strip()

        if not evidence:
            return None

        name = block[0].strip()

        if len(name) < 2:
            return None

        description_lines = block[1:]

        description = (
            " ".join(description_lines).strip()
            or None
        )

        urls = self.URL_PATTERN.findall(
            evidence
        )

        project_url = (
            urls[0].rstrip(".,;:)]}")
            if urls
            else None
        )

        technologies = self._extract_technologies(
            evidence
        )

        return ProjectEntry(
            name=name,
            description=description,
            technologies=technologies,
            project_url=project_url,
            start_date=None,
            end_date=None,
            evidence_text=evidence,
        )

    # ==================================================================
    # TECHNOLOGY EXTRACTION
    # ==================================================================

    @classmethod
    def _extract_technologies(
        cls,
        text: str,
    ) -> list[str]:
        found: list[str] = []

        for technology, pattern in (
            cls.TECHNOLOGY_PATTERNS
        ):
            if pattern.search(text):
                found.append(technology)

        return sorted(
            set(found),
            key=str.lower,
        )


# ======================================================================
# Public function
# ======================================================================


def extract_structured_resume(
    text: str,
) -> StructuredResume:
    """
    Extract structured resume information from plain text.
    """

    extractor = StructuredResumeExtractor()

    return extractor.extract(text)

# Backward-compatible public names used by API/integration tests.
StructuredEducation = EducationEntry
StructuredExperience = ExperienceEntry
StructuredProject = ProjectEntry
