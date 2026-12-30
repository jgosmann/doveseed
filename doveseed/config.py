from dataclasses import dataclass
from typing import Literal


@dataclass(frozen=True)
class SmtpConfig:
    host: str
    user: str
    password: str
    port: int = 0
    ssl_mode: Literal["no-ssl", "start-tls", "tls"] = "start-tls"
    check_hostname: bool = True


@dataclass(frozen=True)
class TemplateVarsConfig:
    display_name: str
    host: str
    sender: str
    confirm_url_format: str = "https://{host}/confirm/{email}?token={token}"


@dataclass(frozen=True)
class Config:
    db: str
    rss: str
    template_vars: TemplateVarsConfig
    email_templates: str
    confirm_timeout_minutes: int
    smtp: SmtpConfig | None = None
