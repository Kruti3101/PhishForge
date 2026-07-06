"""
PhishForge: Phishing Simulation & Awareness Toolkit
=====================================================
Generates realistic phishing email templates based on target profiles,
simulates campaign tracking, and produces organizational risk reports.

LEGAL NOTICE: For authorized security awareness testing ONLY.
Never use against targets without explicit written permission.

Author : Krutika Jagdale
License: MIT
"""

import os
import json
import random
import argparse
from datetime import datetime


# ─────────────────────────────────────────────────────────────────────────────
# Phishing lure templates
# ─────────────────────────────────────────────────────────────────────────────
LURE_TEMPLATES = {
    "credential_harvest": {
        "subject": "Action Required: Your {company} Account Will Be Suspended",
        "body": """Dear {name},

We have detected unusual activity on your {company} account. To prevent suspension,
you must verify your credentials within 24 hours.

Please click the link below to confirm your identity:
    {link}

If you do not verify your account, access will be restricted.

IT Security Team
{company}

---
This is an automated security notification. Do not reply to this email.
""",
        "risk_level": "Critical",
        "technique": "T1566.002 - Spearphishing Link",
        "indicator": "Urgency + credential request"
    },

    "executive_impersonation": {
        "subject": "Quick Request from {executive}",
        "body": """Hi {name},

I'm in a meeting and need your help urgently. Can you process a wire transfer
of $15,000 to a new vendor? I'll explain everything later -- just need it done
before close of business today.

Please confirm once done.

Thanks,
{executive}
CEO, {company}

Sent from my iPhone
""",
        "risk_level": "Critical",
        "technique": "T1078 - Valid Accounts / BEC",
        "indicator": "CEO fraud + urgency + unusual request"
    },

    "it_helpdesk": {
        "subject": "IT: Password Reset Required for {name}",
        "body": """Hello {name},

Our systems have flagged your account for a mandatory password reset due to
our quarterly security policy update.

Click here to reset your password now:
    {link}

This link expires in 2 hours. If you did not request this, contact IT immediately.

{company} IT Helpdesk
""",
        "risk_level": "High",
        "technique": "T1566.001 - Spearphishing Attachment/Link",
        "indicator": "IT impersonation + time pressure"
    },

    "package_delivery": {
        "subject": "Your Package Could Not Be Delivered - Action Required",
        "body": """Dear {name},

We attempted to deliver your package but were unsuccessful.

Tracking Number: {tracking}
Status: Delivery Failed

To reschedule your delivery or update your address, click below:
    {link}

Your package will be returned to sender in 48 hours if no action is taken.

{carrier} Delivery Services
""",
        "risk_level": "Medium",
        "technique": "T1566.002 - Spearphishing Link",
        "indicator": "Delivery lure + urgency"
    },

    "software_update": {
        "subject": "Critical Security Update Required for Your Device",
        "body": """Hi {name},

Your {company} managed device requires an immediate security patch to protect
against a critical vulnerability (CVE-2025-XXXX).

Download and install the update here:
    {link}

Failure to install within 24 hours may result in restricted network access.

{company} IT Security
""",
        "risk_level": "High",
        "technique": "T1566.001 - Malicious Link/Download",
        "indicator": "Software update lure + CVE reference"
    }
}


# ─────────────────────────────────────────────────────────────────────────────
# Target profile builder
# ─────────────────────────────────────────────────────────────────────────────
def build_target_profile(target: dict) -> dict:
    """Enrich a target record with derived OSINT fields."""
    profile = target.copy()
    profile["tracking"] = f"TRK{random.randint(100000, 999999)}"
    profile.setdefault("link", f"https://login.{profile.get('company', 'example').lower().replace(' ', '')}-secure.com/verify")
    profile.setdefault("executive", "Michael Thompson")
    return profile


# ─────────────────────────────────────────────────────────────────────────────
# Campaign simulator
# ─────────────────────────────────────────────────────────────────────────────
class PhishForgeCampaign:
    """Manages a simulated phishing campaign end-to-end."""

    def __init__(self, campaign_name: str, lure_type: str):
        self.campaign_name = campaign_name
        self.lure_type = lure_type
        self.template = LURE_TEMPLATES.get(lure_type)
        if not self.template:
            raise ValueError(f"Unknown lure type: {lure_type}. Choose from: {list(LURE_TEMPLATES.keys())}")
        self.results = []

    def generate_email(self, target: dict) -> dict:
        """Generate a phishing email for a single target."""
        profile = build_target_profile(target)
        subject = self.template["subject"].format(**profile)
        body = self.template["body"].format(**profile)

        # Simulate click behavior (for awareness training reporting)
        clicked = random.random() < profile.get("click_probability", 0.3)
        reported = clicked and random.random() < 0.2
        credentials_entered = clicked and random.random() < 0.5

        result = {
            "target_id": profile.get("id"),
            "name": profile.get("name"),
            "email": profile.get("email"),
            "department": profile.get("department", "Unknown"),
            "subject": subject,
            "body": body,
            "lure_type": self.lure_type,
            "risk_level": self.template["risk_level"],
            "mitre_technique": self.template["technique"],
            "indicator": self.template["indicator"],
            "simulated": {
                "clicked": clicked,
                "reported_suspicious": reported,
                "credentials_entered": credentials_entered
            }
        }
        self.results.append(result)
        return result

    def run_campaign(self, targets: list) -> list:
        """Run campaign against all targets."""
        print(f"\n  Running campaign: {self.campaign_name}")
        print(f"  Lure type      : {self.lure_type}")
        print(f"  Targets        : {len(targets)}")
        print(f"  MITRE Technique: {self.template['technique']}\n")
        for target in targets:
            result = self.generate_email(target)
            status = "CLICKED" if result["simulated"]["clicked"] else "safe  "
            creds = " + CREDS" if result["simulated"]["credentials_entered"] else ""
            reported = " [REPORTED]" if result["simulated"]["reported_suspicious"] else ""
            print(f"  [{status}]{creds}{reported}  {result['name']} ({result['department']})")
        return self.results


# ─────────────────────────────────────────────────────────────────────────────
# Risk report generator
# ─────────────────────────────────────────────────────────────────────────────
def generate_risk_report(results: list, campaign_name: str, output_path: str):
    """Generate a risk-rated organizational awareness report."""
    now = datetime.utcnow().strftime("%Y-%m-%d %H:%M:%S UTC")
    total = len(results)
    clicked = sum(1 for r in results if r["simulated"]["clicked"])
    creds = sum(1 for r in results if r["simulated"]["credentials_entered"])
    reported = sum(1 for r in results if r["simulated"]["reported_suspicious"])

    click_rate = (clicked / total * 100) if total else 0
    cred_rate = (creds / total * 100) if total else 0

    # Risk rating
    if click_rate >= 50:
        org_risk = "CRITICAL"
    elif click_rate >= 30:
        org_risk = "HIGH"
    elif click_rate >= 15:
        org_risk = "MEDIUM"
    else:
        org_risk = "LOW"

    # Department breakdown
    dept_stats = {}
    for r in results:
        dept = r["department"]
        if dept not in dept_stats:
            dept_stats[dept] = {"total": 0, "clicked": 0, "creds": 0}
        dept_stats[dept]["total"] += 1
        if r["simulated"]["clicked"]:
            dept_stats[dept]["clicked"] += 1
        if r["simulated"]["credentials_entered"]:
            dept_stats[dept]["creds"] += 1

    lines = [
        "=" * 70,
        "  PhishForge — Phishing Simulation Risk Report",
        f"  Campaign   : {campaign_name}",
        f"  Generated  : {now}",
        f"  Lure Type  : {results[0]['lure_type'] if results else 'N/A'}",
        f"  MITRE      : {results[0]['mitre_technique'] if results else 'N/A'}",
        "=" * 70,
        "",
        "EXECUTIVE SUMMARY",
        "-" * 40,
        f"  Targets Tested       : {total}",
        f"  Clicked Link         : {clicked} ({click_rate:.1f}%)",
        f"  Entered Credentials  : {creds} ({cred_rate:.1f}%)",
        f"  Reported Suspicious  : {reported}",
        f"  Organization Risk    : {org_risk}",
        "",
        "DEPARTMENT BREAKDOWN",
        "-" * 40,
    ]

    for dept, stats in sorted(dept_stats.items()):
        dept_click_rate = (stats["clicked"] / stats["total"] * 100) if stats["total"] else 0
        lines.append(f"  {dept:<25} Clicked: {stats['clicked']}/{stats['total']} ({dept_click_rate:.0f}%)  |  Creds: {stats['creds']}")

    lines += [
        "",
        "ATTACK INDICATORS OBSERVED",
        "-" * 40,
        f"  {results[0]['indicator'] if results else 'N/A'}",
        "",
        "RISK-RATED FINDINGS",
        "-" * 40,
        f"  Finding 1 [{results[0]['risk_level'] if results else 'N/A'}]: {click_rate:.1f}% of employees clicked a simulated phishing link.",
        f"  Finding 2 [HIGH]  : {cred_rate:.1f}% submitted credentials to a simulated malicious page.",
        f"  Finding 3 [MEDIUM]: Only {reported} employee(s) reported the suspicious email.",
        "",
        "RECOMMENDATIONS",
        "-" * 40,
        "  1. Mandatory phishing awareness training for all departments above 20% click rate.",
        "  2. Implement email gateway controls to flag external sender spoofing.",
        "  3. Deploy MFA across all systems to mitigate credential harvesting impact.",
        "  4. Establish a one-click phishing report button in email client.",
        "  5. Re-test in 60 days to measure improvement after training.",
        "",
        "MITRE ATT&CK MAPPING",
        "-" * 40,
        f"  Technique : {results[0]['mitre_technique'] if results else 'N/A'}",
        "  Tactic    : Initial Access",
        "  Reference : https://attack.mitre.org/techniques/T1566/",
        "",
        "=" * 70,
    ]

    with open(output_path, "w") as f:
        f.write("\n".join(lines))
    print(f"\n  Report saved → {output_path}")


# ─────────────────────────────────────────────────────────────────────────────
# Sample targets
# ─────────────────────────────────────────────────────────────────────────────
SAMPLE_TARGETS = [
    {"id": "T001", "name": "Alice Johnson",  "email": "alice.johnson@acmecorp.com",  "department": "Finance",    "company": "AcmeCorp", "click_probability": 0.6},
    {"id": "T002", "name": "Bob Martinez",   "email": "bob.martinez@acmecorp.com",   "department": "IT",         "company": "AcmeCorp", "click_probability": 0.2},
    {"id": "T003", "name": "Carol Singh",    "email": "carol.singh@acmecorp.com",    "department": "HR",         "company": "AcmeCorp", "click_probability": 0.5},
    {"id": "T004", "name": "David Kim",      "email": "david.kim@acmecorp.com",      "department": "Finance",    "company": "AcmeCorp", "click_probability": 0.4},
    {"id": "T005", "name": "Eva Patel",      "email": "eva.patel@acmecorp.com",      "department": "Legal",      "company": "AcmeCorp", "click_probability": 0.35},
    {"id": "T006", "name": "Frank Nguyen",   "email": "frank.nguyen@acmecorp.com",   "department": "IT",         "company": "AcmeCorp", "click_probability": 0.15},
    {"id": "T007", "name": "Grace Lee",      "email": "grace.lee@acmecorp.com",      "department": "Marketing",  "company": "AcmeCorp", "click_probability": 0.55},
    {"id": "T008", "name": "Henry Brown",    "email": "henry.brown@acmecorp.com",    "department": "Operations", "company": "AcmeCorp", "click_probability": 0.45},
    {"id": "T009", "name": "Iris Chen",      "email": "iris.chen@acmecorp.com",      "department": "HR",         "company": "AcmeCorp", "click_probability": 0.5},
    {"id": "T010", "name": "James Wilson",   "email": "james.wilson@acmecorp.com",   "department": "Marketing",  "company": "AcmeCorp", "click_probability": 0.6},
]


# ─────────────────────────────────────────────────────────────────────────────
# CLI
# ─────────────────────────────────────────────────────────────────────────────
def main():
    parser = argparse.ArgumentParser(description="PhishForge: Phishing Simulation & Awareness Toolkit")
    parser.add_argument("--targets", "-t", help="JSON file with target list (uses built-in samples if omitted)")
    parser.add_argument("--lure", "-l", default="credential_harvest",
                        choices=list(LURE_TEMPLATES.keys()),
                        help="Phishing lure type (default: credential_harvest)")
    parser.add_argument("--campaign", "-c", default="Q3 Security Awareness Test",
                        help="Campaign name for reporting")
    parser.add_argument("--output", "-o",
                        default=f"phishforge_report_{datetime.utcnow().strftime('%Y%m%d_%H%M%S')}.txt",
                        help="Output report file path")
    parser.add_argument("--json-out", "-j", help="Also save raw results as JSON")
    parser.add_argument("--list-lures", action="store_true", help="List all available lure types")
    args = parser.parse_args()

    if args.list_lures:
        print("\nAvailable lure types:")
        for name, tmpl in LURE_TEMPLATES.items():
            print(f"  {name:<30} [{tmpl['risk_level']}] {tmpl['technique']}")
        return

    print("\n" + "=" * 60)
    print("  PhishForge: Phishing Simulation & Awareness Toolkit")
    print("  AUTHORIZED SECURITY TESTING ONLY")
    print("=" * 60)

    # Load targets
    if args.targets:
        with open(args.targets) as f:
            targets = json.load(f)
        print(f"\n  Loaded {len(targets)} targets from {args.targets}")
    else:
        targets = SAMPLE_TARGETS
        print(f"\n  Using {len(targets)} built-in sample targets")

    # Run campaign
    campaign = PhishForgeCampaign(args.campaign, args.lure)
    results = campaign.run_campaign(targets)

    # Save JSON
    if args.json_out:
        with open(args.json_out, "w") as f:
            json.dump(results, f, indent=2)
        print(f"\n  Raw results saved → {args.json_out}")

    # Generate report
    generate_risk_report(results, args.campaign, args.output)

    # Summary
    clicked = sum(1 for r in results if r["simulated"]["clicked"])
    print(f"\n  Campaign complete. {clicked}/{len(results)} targets clicked.")
    print(f"  Full report → {args.output}")
    print("=" * 60 + "\n")


if __name__ == "__main__":
    main()
