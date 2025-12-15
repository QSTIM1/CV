from __future__ import annotations

import json
import re
from dataclasses import dataclass, asdict
from pathlib import Path
from typing import List, Optional, Sequence


@dataclass
class CandidateProfile:
    name: Optional[str]
    email: Optional[str]
    phone: Optional[str]
    summary: Optional[str]
    skills: List[str]
    languages: List[str]
    education: List[str]
    experience: List[str]
    certifications: List[str]

    def to_json(self) -> str:
        return json.dumps(asdict(self), ensure_ascii=False, indent=2)


def _first_match(pattern: re.Pattern[str], text: str) -> Optional[str]:
    match = pattern.search(text)
    return match.group(0) if match else None


SECTION_HEADERS = {
    "summary",
    "samenvatting",
    "profiel",
    "over mij",
    "skills",
    "vaardigheden",
    "languages",
    "talen",
    "certifications",
    "certificeringen",
    "education",
    "opleiding",
    "opleidingen",
    "experience",
    "werkervaring",
    "professionele ervaring",
}


def _collect_section_lines(section_names: Sequence[str], text: str) -> List[str]:
    lines = text.splitlines()
    collected: List[str] = []
    capture = False
    for line in lines:
        normalized = line.lower().strip(":-• ")
        if normalized in section_names:
            capture = True
            continue

        if capture and normalized in SECTION_HEADERS:
            break

        if capture and line.strip():
            collected.append(line.strip("- •"))
    return [entry for entry in collected if entry]


def _split_keywords(section_names: Sequence[str], text: str) -> List[str]:
    raw = _collect_section_lines(section_names, text)
    keywords: List[str] = []
    for line in raw:
        parts = re.split(r",|/|\\|\s{2,}", line)
        for part in parts:
            cleaned = part.strip()
            if cleaned:
                keywords.append(cleaned)
    return keywords


def parse_cv(text: str) -> CandidateProfile:
    email_pattern = re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]+", re.IGNORECASE)
    phone_pattern = re.compile(r"\+?\d[\d \-]{8,}")

    email = _first_match(email_pattern, text)
    phone = _first_match(phone_pattern, text)

    name_candidates = [line.strip() for line in text.splitlines() if line.strip()][:3]
    name = None
    if name_candidates:
        first = name_candidates[0]
        if not re.search(email_pattern, first) and not re.search(phone_pattern, first):
            name = first

    summary = None
    summary_lines = _collect_section_lines(
        ("summary", "samenvatting", "profiel", "over mij"), text
    )
    if summary_lines:
        summary = " ".join(summary_lines)

    skills = _split_keywords(("skills", "vaardigheden"), text)
    languages = _split_keywords(("languages", "talen"), text)
    certifications = _split_keywords(("certifications", "certificeringen"), text)

    education = _collect_section_lines(("education", "opleiding", "opleidingen"), text)
    experience = _collect_section_lines(("experience", "werkervaring", "professionele ervaring"), text)

    return CandidateProfile(
        name=name,
        email=email,
        phone=phone,
        summary=summary,
        skills=skills,
        languages=languages,
        education=education,
        experience=experience,
        certifications=certifications,
    )


def parse_file(path: Path) -> CandidateProfile:
    content = path.read_text(encoding="utf-8")
    return parse_cv(content)


def cli(args: Optional[Sequence[str]] = None) -> int:
    import argparse

    parser = argparse.ArgumentParser(description="Parse a CV text file into structured data")
    parser.add_argument("file", type=Path, help="Pad naar het tekstbestand van het CV")
    parser.add_argument(
        "--format",
        choices=["json", "pretty"],
        default="json",
        help="Uitvoerformaat (json of pretty)",
    )

    namespace = parser.parse_args(args)
    profile = parse_file(namespace.file)

    if namespace.format == "json":
        print(profile.to_json())
    else:
        print("Naam     :", profile.name or "onbekend")
        print("Email    :", profile.email or "onbekend")
        print("Telefoon :", profile.phone or "onbekend")
        if profile.summary:
            print("Samenvatting:", profile.summary)
        if profile.skills:
            print("Vaardigheden:", ", ".join(profile.skills))
        if profile.languages:
            print("Talen:", ", ".join(profile.languages))
        if profile.education:
            print("Opleiding:")
            for item in profile.education:
                print(" -", item)
        if profile.experience:
            print("Werkervaring:")
            for item in profile.experience:
                print(" -", item)
        if profile.certifications:
            print("Certificeringen:")
            for item in profile.certifications:
                print(" -", item)
    return 0


if __name__ == "__main__":
    raise SystemExit(cli())
