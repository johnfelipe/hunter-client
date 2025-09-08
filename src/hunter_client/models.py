"""Data models for Hunter.io API responses."""

from typing import Any

from pydantic import BaseModel, Field


class Source(BaseModel):
    """Model for source information."""

    domain: str | None = None
    uri: str | None = None
    extracted_on: str | None = None
    last_seen_on: str | None = None
    still_on_page: bool | None = None


class Email(BaseModel):
    """Model for email information."""

    value: str = Field(..., description='Email address')
    type: str | None = Field(None, description='Type of email (personal or generic)')
    confidence: int | None = Field(None, description='Confidence score')
    sources: list[Source] | None = Field(default_factory=list)
    first_name: str | None = None
    last_name: str | None = None
    position: str | None = None
    seniority: str | None = None
    department: str | None = None
    linkedin: str | None = None
    twitter: str | None = None
    phone_number: str | None = None
    verification: dict[str, Any] | None = None


class DomainSearchResponse(BaseModel):
    """Model for domain search response."""

    domain: str
    disposable: bool = False
    webmail: bool = False
    accept_all: bool = False
    pattern: str | None = None
    organization: str | None = None
    description: str | None = None
    industry: str | None = None
    technologies: list[str] | None = Field(default_factory=list)
    country: str | None = None
    state: str | None = None
    city: str | None = None
    postal_code: str | None = None
    street: str | None = None
    headcount: str | None = None
    company_type: str | None = None
    emails: list[Email] = Field(default_factory=list)


class EmailFinderResponse(BaseModel):
    """Model for email finder response."""

    email: str | None = None
    score: int | None = None
    domain: str | None = None
    first_name: str | None = None
    last_name: str | None = None
    full_name: str | None = None
    position: str | None = None
    twitter: str | None = None
    linkedin: str | None = None
    company: str | None = None
    sources: list[Source] | None = Field(default_factory=list)


class EmailVerifierResponse(BaseModel):
    """Model for email verifier response."""

    result: str = Field(..., description='Verification result')
    score: int | None = Field(None, description='Verification score')
    email: str = Field(..., description='Email address')
    regexp: bool | None = None
    gibberish: bool | None = None
    disposable: bool | None = None
    webmail: bool | None = None
    mx_records: bool | None = None
    smtp_server: bool | None = None
    smtp_check: bool | None = None
    accept_all: bool | None = None
    block: bool | None = None
    sources: list[Source] | None = Field(default_factory=list)
