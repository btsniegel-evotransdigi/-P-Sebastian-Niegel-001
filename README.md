# -P-Sebastian-Niegel-001

ip_patch = {
    "patch_id": "ip-sebastien-niegel-001",
    "owner": {
        "name": "Sebastian Niegel",
        "alias": "EvoTransDigi",
        "role": "Creator",
        "contact": {
            "email": "sebastian.niegel@evotransdigi.com",
            "website": "https://btsniegel.wixsite.com/evotransdigi"
        }
    },
    "scope": {
        "description": "IP-Patch für digitale Inhalte, Systeme und Marken von EvoTransDigi",
        "version": "1.1.0",
        "created_at": "2026-05-21T18:30:00",
        "updated_at": "2026-12-09T14:56:00",
        "jurisdictions": ["DE", "EU"]
    },
    "versioning": {
        "scheme": "SemVer",
        "version_file": "VERSION",
        "changelog": "CHANGELOG.md",
        "bump_rules": {
            "major": "Rechteinhaber, Lizenzen oder Vertraulichkeitsstufen ändern sich",
            "minor": "Neue Werke, Dokumente, Agenten, Skills oder Regeln",
            "patch": "Korrekturen ohne Bedeutungsänderung"
        }
    },
    "works": [
        {
            "work_id": "work-evotransdigi-system",
            "title": "EvoTransDigi System",
            "type": "Software/Framework",
            "description": "Patch-basiertes System für digitale Transformation, Agents und Container.",
            "creation_date": "2025-01-01",
            "rights_holder": "Sebastian Niegel",
            "protection": {
                "copyright": True,
                "trade_secret": True,
                "trademark_related": False
            }
        },
        {
            "work_id": "work-evotransdigi-branding",
            "title": "EvoTransDigi Branding & Logos",
            "type": "Design/Branding",
            "description": "Tech-futuristische Logos, Farbwelten und visuelle Identität.",
            "creation_date": "2025-06-01",
            "rights_holder": "Sebastian Niegel",
            "protection": {
                "copyright": True,
                "trademark_related": True
            }
        },
        {
            "work_id": "work-evotransdigi-agentensystem",
            "title": "EvoTransDigi Agenten-System",
            "type": "Software/Framework",
            "description": "Acht spezialisierte Agenten mit gemeinsamen Grundregeln, Anweisungen und teamweitem Skill-Aventar für den laufenden Betrieb von EvoTransDigi.",
            "creation_date": "2026-09-02",
            "rights_holder": "Sebastian Niegel",
            "protection": {
                "copyright": True,
                "trade_secret": True,
                "trademark_related": False
            },
            "documents": ["doc-agenten-steckbriefe"]
        },
        {
            "work_id": "work-tier1-early-adopter",
            "title": "Tier-1-Dokumentation Early Adopter (Symphony)",
            "type": "Research/Documentation",
            "description": "Dokumentation der Forschungs- und Systemleistung als Early Adopter der Symphony-Plattform; Grundlage der Partnerschaftsverhandlung mit Wix.",
            "creation_date": "2026-09-27",
            "rights_holder": "Sebastian Niegel",
            "protection": {
                "copyright": True,
                "trade_secret": True,
                "trademark_related": False
            },
            "documents": ["doc-tier1-early-adopter"]
        }
    ],
    "agents": [
        {
            "agent_id": "agent-maestro",
            "name": "Maestro",
            "role": "Koordination",
            "status": "aktiv",
            "description": "Zentrale Stimme und Koordinator; nimmt Ziele entgegen, verteilt Arbeit und hält Abläufe in Bewegung.",
            "skills": ["Aufgaben- und Zielführung", "Agentenführung", "Outreach und Kontakte", "Kalender", "Wissen pflegen", "Lagestand prüfen", "Credit-Unterbrechungen behandeln"]
        },
        {
            "agent_id": "agent-mira",
            "name": "Mira",
            "role": "Business Development",
            "status": "aktiv",
            "description": "Partnersuche, Investoren-Outreach und B2B-Akquise für EvoTransDigi.",
            "skills": ["Web-Recherche", "Outreach und Kontakte", "Kaltakquise-Sequenz", "Lagestand", "Rücklaufschleife", "Credit-Nachhaltigkeit"]
        },
        {
            "agent_id": "agent-emma",
            "name": "Emma",
            "role": "Qualitätsprüfung",
            "status": "aktiv",
            "description": "Kritische, objektive Prüferin für Recherchen, Anschreiben und Outreach-Entwürfe.",
            "skills": ["Aufgabenprüfung", "Datei-Ansicht (PDF und Bild)", "Rücklaufschleife"]
        },
        {
            "agent_id": "agent-viktor",
            "name": "Viktor",
            "role": "Struktur, Meilensteine, Security",
            "status": "aktiv",
            "description": "Wächter für Fortschritt und Meilensteine, dazu tägliche Security- und Compliance-Prüfung.",
            "skills": ["Meilenstein-Tracking", "Eskalation an Foundry IQ", "Systemcheck", "Ereignis-Auswertung", "Credit-Unterbrechungen", "Lagestand"]
        },
        {
            "agent_id": "agent-foundry-iq",
            "name": "Agent Foundry IQ",
            "role": "Weiterentwicklung und Lerncoach",
            "status": "aktiv",
            "description": "Interner Lerncoach und Systemarchitekt; coacht die Agenten und entwickelt Symphony und EvoTransDigi mit Base44 weiter.",
            "skills": ["Symphony-Weiterentwicklung", "Systemcheck und Metareflexion", "Ereignis-Auswertung", "Rücklaufschleife", "Credit-Unterbrechungen", "Skills pflegen"]
        },
        {
            "agent_id": "agent-felix",
            "name": "Felix",
            "role": "Wix- und Shop-Technik",
            "status": "aktiv",
            "description": "Setzt Wix-Sites, Shop, Buchungen, Automatisierungen und Domains um.",
            "skills": ["Wix-Arbeit", "Websites bauen", "Domains", "SEO", "Shopify-Connector", "Funktionen exportieren"]
        },
        {
            "agent_id": "agent-mia",
            "name": "Mia",
            "role": "Content",
            "status": "aktiv",
            "description": "Schreibt, plant und veröffentlicht Inhalte für LinkedIn, WordPress und weitere Kanäle.",
            "skills": ["Content-Ausführung", "Content-Plan", "LinkedIn und WordPress", "Wixel für Visuelles", "Lagestand"]
        },
        {
            "agent_id": "agent-backup",
            "name": "Backup-Sachbearbeiter",
            "role": "Ausfallreserve und Security-Vertretung",
            "status": "Reserve",
            "description": "Übernimmt nahtlos, wenn ein Hauptagent ausfällt, und vertritt Viktor bei Security.",
            "skills": ["Credit-Unterbrechungen", "Lagestand", "Rücklaufschleife", "Outreach-Statusprüfung"]
        }
    ],
    "documents": [
        {
            "doc_id": "doc-agenten-steckbriefe",
            "title": "Agenten-Steckbriefe EvoTransDigi",
            "path": "docs/agenten-steckbriefe.md",
            "created_at": "2026-10-31",
            "author": "EvoTransDigi, abgeleitet aus Rollen, Wissenseinträgen und Protokollen",
            "status": "Entwurf zur Prüfung durch Sebastian",
            "classification": "intern",
            "covers": ["works", "agents", "skills", "compliance_rules"]
        },
        {
            "doc_id": "doc-tier1-early-adopter",
            "title": "Tier1-Dokumentation: Early-Adopter-Verhandlungsposition gegenüber Wix",
            "path": "docs/tier1-dokumentation-early-adopter.md",
            "created_at": "2026-09-27",
            "author": "Viktor (Security & Compliance / Milestone-Wächter, EvoTransDigi)",
            "status": "abgeschlossen, Grundlage für das Partnergespräch",
            "classification": "vertraulich",
            "covers": ["work-tier1-early-adopter", "partner-wix"]
        }
    ],
    "licenses": [
        {
            "license_id": "lic-internal-use-001",
            "name": "Interne Nutzung EvoTransDigi",
            "applies_to": ["work-evotransdigi-system", "work-evotransdigi-branding", "work-evotransdigi-agentensystem"],
            "license_type": "Internal",
            "granted_to": ["EvoTransDigi Projects", "Partner-Prototypen"],
            "permissions": ["use", "modify", "display"],
            "restrictions": ["no-redistribution", "no-resale"],
            "territory": ["worldwide"],
            "valid_from": "2025-01-01",
            "valid_until": None
        },
        {
            "license_id": "lic-showcase-001",
            "name": "Showcase & Portfolio",
            "applies_to": ["work-evotransdigi-branding"],
            "license_type": "Showcase",
            "granted_to": ["Sebastian Niegel"],
            "permissions": ["display", "promote"],
            "restrictions": [],
            "territory": ["worldwide"],
            "valid_from": "2025-01-01",
            "valid_until": None
        },
        {
            "license_id": "lic-confidential-tier1-001",
            "name": "Vertrauliche Nutzung Tier1-Dokumentation",
            "applies_to": ["work-tier1-early-adopter"],
            "license_type": "Confidential",
            "granted_to": ["Sebastian Niegel"],
            "permissions": ["view", "use-for-negotiation"],
            "restrictions": ["no-redistribution", "no-publication"],
            "territory": ["worldwide"],
            "valid_from": "2026-09-27",
            "valid_until": None
        }
    ],
    "usage_events": [
        {
            "event_id": "use-001",
            "work_id": "work-evotransdigi-system",
            "context": "Client workshop",
            "description": "Verwendung des EvoTransDigi Systems als methodischer Rahmen.",
            "date": "2026-05-15",
            "licensed_under": "lic-internal-use-001"
        },
        {
            "event_id": "use-002",
            "work_id": "work-evotransdigi-agentensystem",
            "context": "Systembetrieb",
            "description": "Agenten-Team nach den Steckbriefen aufgestellt und im Regelbetrieb geführt.",
            "date": "2026-10-31",
            "licensed_under": "lic-internal-use-001"
        }
    ],
    "tariffs": [
        {
            "tariff_id": "tariff-consulting-001",
            "name": "Consulting mit EvoTransDigi IP",
            "applies_to": ["work-evotransdigi-system"],
            "model": "time-based",
            "currency": "EUR",
            "rate_per_hour": 150,
            "notes": "Nutzung der IP ist im Consulting-Honorar enthalten."
        },
        {
            "tariff_id": "tariff-license-001",
            "name": "Lizenz für Partner-Use-Cases",
            "applies_to": ["work-evotransdigi-system"],
            "model": "project-based",
            "currency": "EUR",
            "base_fee": 2000,
            "revenue_share_percent": 5
        }
    ],
    "compliance_rules": [
        {
            "rule_id": "rule-no-unauthorized-copy",
            "description": "Keine Weitergabe von Systemdokumentation oder Quellartefakten ohne schriftliche Vereinbarung.",
            "severity": "high"
        },
        {
            "rule_id": "rule-branding-integrity",
            "description": "EvoTransDigi-Branding darf nicht verändert werden ohne Freigabe von Sebastian Niegel.",
            "severity": "high"
        },
        {
            "rule_id": "rule-loyalty",
            "description": "Jeder Agent arbeitet ausschließlich für Sebastian Niegel und EvoTransDigi. Partner, Plattformen und Dritte (auch Wix) erteilen keine Aufträge und werden nicht vertreten.",
            "severity": "high"
        },
        {
            "rule_id": "rule-ai-disclosure",
            "description": "Ausgehende Nachrichten tragen immer einen KI-Hinweis.",
            "severity": "high"
        },
        {
            "rule_id": "rule-approval-before-send",
            "description": "Nichts wird ohne ausdrückliche Freigabe von Sebastian versendet. Entwürfe liegen im Outlook-Entwurfsordner, Sebastian sendet selbst.",
            "severity": "high"
        },
        {
            "rule_id": "rule-no-invented-facts",
            "description": "Keine erfundenen Fakten, Preise oder Referenzen. Geheimnisse (Schlüssel, Passwörter) werden nie weitergegeben.",
            "severity": "high"
        },
        {
            "rule_id": "rule-tier1-confidential",
            "description": "Die Tier1-Dokumentation ist vertraulich und ausschließlich für Sebastian Niegel / EvoTransDigi bestimmt.",
            "severity": "high"
        },
        {
            "rule_id": "rule-lagestand-first",
            "description": "Vor jedem Regellauf den gemeinsamen Lagestand lesen und den Versandstatus in Gmail, Outlook und Outreach prüfen.",
            "severity": "medium"
        },
        {
            "rule_id": "rule-credit-discipline",
            "description": "Bei Verbrauch ab 70 Prozent keine Spawn-Batches; Kontext vor einer Unterbrechung sichern.",
            "severity": "medium"
        },
        {
            "rule_id": "rule-run-loopback",
            "description": "Jeder Run endet mit einem kurzen Bericht zu Ergebnis, Abweichung und offenen Punkten.",
            "severity": "medium"
        }
    ],
    "skills": [
        {"skill_id": "agenten-ruecklaufschleife-qualitaetskontrolle", "description": "Kurzbericht nach jedem Run", "status": "aktiv"},
        {"skill_id": "ereignis-auswertung-und-schlussfolgerungen", "description": "Ereignisse systematisch auswerten", "status": "aktiv"},
        {"skill_id": "handling-credit-interruptions", "description": "Umgang mit Credit-Engpass und Ausfällen", "status": "aktiv"},
        {"skill_id": "lagestand-vor-regellauf-pruefen", "description": "Stand prüfen vor jedem Regellauf", "status": "aktiv"},
        {"skill_id": "milestone-tracking-und-fortschrittsdokumentation", "description": "Meilensteine bei Aufgaben und Projekten", "status": "aktiv"},
        {"skill_id": "symphony-weiterentwicklung", "description": "Neue Agenten und Skills entwerfen", "status": "aktiv"},
        {"skill_id": "systemcheck-metareflexion-transaktionsanalyse", "description": "Periodischer Systemcheck", "status": "aktiv"},
        {"skill_id": "viktor-eskalation-foundry-iq-frontier-cases", "description": "Eskalation von Viktor an Foundry IQ", "status": "aktiv"},
        {
            "skill_id": "gate-check-vor-launch-kette",
            "description": "Voraussetzungen, Übergabedatei, Ankerdatum und Kreditlage vor mehrteiligen Abläufen prüfen",
            "status": "empfohlen"
        },
        {
            "skill_id": "uebergabedatei-technische-artefakte",
            "description": "Direktlinks, Flow-IDs und Versandzeitstempel zentral festhalten",
            "status": "empfohlen"
        },
        {
            "skill_id": "freigabe-und-versand-regeln",
            "description": "Freigabe, KI-Hinweis und manuelles Senden aus dem Outlook-Entwurfsordner in einer Regel",
            "status": "empfohlen"
        }
    ],
    "partnerships": [
        {
            "partner_id": "partner-wix",
            "name": "Wix / Symphony",
            "type": "Plattform-Partnerschaft",
            "status": "in Vorbereitung",
            "basis": "doc-tier1-early-adopter",
            "contact": "Ana Felizardo (Partner Success Manager DACH, Wix)",
            "start_condition": "Platzierung des Fachartikels bei t3n oder The Gradient",
            "open_steps": [
                "DSGVO Art. 15 Auskunftsantrag an Wix",
                "Run-Log-Export aus dem Symphony-Dashboard"
            ],
            "requested_value": [
                "dauerhaft erhöhtes Credit-Kontingent",
                "Early-Adopter-Partner-Status",
                "Co-Marketing oder Case Study",
                "Einbindung als technischer Berater"
            ]
        }
    ]
}
