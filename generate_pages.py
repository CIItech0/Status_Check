#!/usr/bin/env python3
"""
generate_pages.py — Optional helper to regenerate statusCheck HTML files.

Run:  python3 generate_pages.py
Output: Writes index.html, privacy-policy.html, terms.html, data-deletion.html
        into the same directory as this script.

The generated site is plain static HTML and does not require this script
to function on GitHub Pages.
"""

import os

# ---- Configuration ----

APP_NAME = "statusCheck"
ORG_NAME = "Copyright Integrity International"
ORG_TAGLINE = "taking rights seriously"
CONTACT_EMAIL = "automation@copyrightintegrity.com"
LAST_UPDATED = "May 15, 2026"
BRAND_ICON = "SC"
SUBTITLE = "Internal Meta &amp; Instagram API Utility"

# ---- Shared HTML fragments ----

def top_bar():
    return f"""  <header class="top-bar">
    <div class="inner">
      <a href="index.html" class="brand">
        <div class="brand-icon">{BRAND_ICON}</div>
        <div class="brand-text">
          <div class="brand-name">status<span>Check</span></div>
          <div class="brand-sub">{SUBTITLE}</div>
        </div>
      </a>
    </div>
  </header>"""


def nav(active=""):
    items = [
        ("Home", "index.html"),
        ("Privacy Policy", "privacy-policy.html"),
        ("Terms of Service", "terms.html"),
        ("Data Deletion", "data-deletion.html"),
    ]
    links = []
    for label, href in items:
        cls = ' class="active"' if label == active else ""
        links.append(f'      <a href="{href}"{cls}>{label}</a>')
    return f"""  <nav class="site-nav">
    <div class="inner">
{chr(10).join(links)}
    </div>
  </nav>"""


def footer():
    return f"""  <footer class="site-footer">
    <div class="inner">
      <div class="footer-brand">{ORG_NAME}</div>
      <div class="footer-tagline">{ORG_TAGLINE}</div>
      <span class="year"></span> &middot; All rights reserved
      <div class="footer-links">
        <a href="privacy-policy.html">Privacy</a>
        <a href="terms.html">Terms</a>
        <a href="data-deletion.html">Data Deletion</a>
      </div>
    </div>
  </footer>
  <script src="script.js"></script>
</body>
</html>"""


def head(title):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{title} — {APP_NAME}</title>
  <link rel="stylesheet" href="style.css">
</head>
<body>"""


def contact_block(purpose="Questions"):
    return f"""      <div class="contact-block">
        <p>
          <strong>{purpose}:</strong><br>
          <a href="mailto:{CONTACT_EMAIL}">{CONTACT_EMAIL}</a>
        </p>
      </div>"""


# ---- Pages ----

def index_html():
    return f"""{head(APP_NAME)}
{top_bar()}
{nav("Home")}

  <section class="hero">
    <div class="inner">
      <div class="label">Meta Developer App</div>
      <h2>Account &amp; Content Status for Authorized Workflows</h2>
      <p>
        statusCheck is a private utility operated by {ORG_NAME}.
        It interacts with Meta and Instagram APIs for authorized copyright, compliance,
        security, and operational workflows. This site provides the required policy pages
        for the app.
      </p>
    </div>
  </section>

  <main>
    <div class="inner">

      <div class="card-grid">
        <a href="privacy-policy.html" class="card">
          <h3>Privacy Policy</h3>
          <p>What data may be processed, how it is used, and your rights regarding personal information.</p>
        </a>
        <a href="terms.html" class="card">
          <h3>Terms of Service</h3>
          <p>Authorized use, prohibited use, access conditions, and limitations of the tool.</p>
        </a>
        <a href="data-deletion.html" class="card">
          <h3>Data Deletion</h3>
          <p>How to request deletion of your data associated with this application.</p>
        </a>
      </div>

      <div class="info-section">
        <h3>What statusCheck Does</h3>
        <p>
          The tool supports a limited set of authorized internal workflows. These include
          account status checks on Meta and Instagram platforms, content and media metadata
          review for copyright and compliance purposes, audit and security checks tied to
          ongoing enforcement actions, and operational review of accounts or pages under
          investigation.
        </p>
        <p>
          All usage is tied to specific operational needs within {ORG_NAME}.
          The tool does not perform any actions outside its authorized scope, and it is not
          available for general or public use.
        </p>

        <h3>Authorized Use Only</h3>
        <p>
          statusCheck is an internal/personal tool. Access is restricted to authorized personnel
          within {ORG_NAME} who have been granted explicit permission in
          connection with their duties. Unauthorized use is prohibited and may result in
          immediate revocation of access.
        </p>

{contact_block("Questions or concerns")}
      </div>

    </div>
  </main>

{footer()}"""


def privacy_html():
    return f"""{head("Privacy Policy")}
{top_bar()}
{nav("Privacy Policy")}

  <section class="page-header">
    <div class="inner">
      <h2>Privacy Policy</h2>
      <div class="updated">Last updated: {LAST_UPDATED}</div>
    </div>
  </section>

  <main>
    <div class="inner">

      <p>
        This policy applies to <strong>{APP_NAME}</strong>, operated by <strong>{ORG_NAME}</strong>.
        {APP_NAME} is an internal/personal tool that interacts with the Meta Platform and Instagram APIs for
        authorized workflows related to copyright protection, compliance, security, and operational review.
      </p>

      <h3>Data That May Be Processed</h3>
      <p>
        When used in authorized workflows, {APP_NAME} may process the following categories of data
        obtained through the Meta and Instagram APIs:
      </p>
      <ul class="data-list">
        <li>Meta or Instagram account identifiers</li>
        <li>Usernames</li>
        <li>Account and page metadata</li>
        <li>Media metadata</li>
        <li>Permission scopes</li>
        <li>API responses</li>
        <li>Access tokens</li>
        <li>Status information</li>
        <li>Compliance notes</li>
        <li>Operational logs</li>
        <li>Audit logs</li>
      </ul>

      <h3>How Data Is Used</h3>
      <p>
        Data processed by {APP_NAME} is used exclusively for authorized workflows. These include
        copyright enforcement, compliance verification, security assessments, account and content
        review, and internal operational tasks. No data is used for advertising, profiling, audience
        targeting, or any purpose outside of these authorized activities.
      </p>

      <h3>Data Is Not Sold</h3>
      <div class="callout">
        <p>
          <strong>User data processed by {APP_NAME} is not sold to any third party.</strong>
          This includes account identifiers, metadata, API responses, and any other information
          obtained through the tool's authorized operations.
        </p>
      </div>

      <h3>Data Sharing</h3>
      <p>
        Data is not shared outside of {ORG_NAME} except where required for:
      </p>
      <ul>
        <li>Service operation and technical maintenance</li>
        <li>Security incident response and prevention</li>
        <li>Legal compliance and regulatory obligations</li>
        <li>Rights enforcement on behalf of rights holders</li>
        <li>Fraud prevention and detection</li>
        <li>Internal and external audit requirements</li>
      </ul>
      <p>
        Any sharing under these circumstances is limited to what is necessary for the specific
        purpose and is subject to appropriate safeguards.
      </p>

      <h3>Data Retention</h3>
      <p>
        Data is retained only as long as required for operational, legal, compliance, security,
        or audit purposes. When data is no longer needed for any of these reasons, it is securely
        deleted. Retention periods may vary depending on the type of data, the applicable legal
        framework, and the specific operational context.
      </p>

      <h3>Data Deletion Requests</h3>
      <p>
        To request deletion of your data associated with {APP_NAME}, send an email to
        <a href="mailto:{CONTACT_EMAIL}">{CONTACT_EMAIL}</a>
        and include the relevant Meta or Instagram account identifier. For full details, see the
        <a href="data-deletion.html">Data Deletion</a> page.
      </p>

{contact_block("Privacy inquiries")}

    </div>
  </main>

{footer()}"""


def terms_html():
    return f"""{head("Terms of Service")}
{top_bar()}
{nav("Terms of Service")}

  <section class="page-header">
    <div class="inner">
      <h2>Terms of Service</h2>
      <div class="updated">Last updated: {LAST_UPDATED}</div>
    </div>
  </section>

  <main>
    <div class="inner">

      <p>
        These terms apply to <strong>{APP_NAME}</strong>, operated by <strong>{ORG_NAME}</strong>.
        {APP_NAME} is an internal/personal tool. It is not a public service and is not available for general use.
      </p>

      <h3>Authorized Use Only</h3>
      <p>
        {APP_NAME} may only be used by authorized personnel within {ORG_NAME}.
        Access is granted on a need-to-use basis and is tied to specific operational responsibilities.
        Use is restricted to the following purposes:
      </p>
      <ul>
        <li>Copyright enforcement and monitoring workflows</li>
        <li>Compliance verification and regulatory workflows</li>
        <li>Security checks and incident response</li>
        <li>Account and content status checks for authorized investigations</li>
        <li>Operational review and audit support</li>
      </ul>

      <h3>Prohibited Use</h3>
      <p>The following activities are strictly prohibited:</p>
      <ul>
        <li>Unauthorized access to any account, data, or system</li>
        <li>Use of Meta or Instagram APIs beyond their approved scope and permissions</li>
        <li>Any use outside of approved business purposes</li>
        <li>Storing, transmitting, or sharing credentials insecurely</li>
        <li>Sharing access with unauthorized individuals</li>
      </ul>

      <h3>Access and Revocation</h3>
      <p>
        Access to {APP_NAME} is managed internally and may be changed, restricted, or removed at
        any time without prior notice. Authorized users who violate these terms, applicable internal
        policies, or the Meta Platform Terms may lose access immediately. No appeal process is
        guaranteed, though users may raise concerns through the contact below.
      </p>

      <h3>No Warranties</h3>
      <p>
        {APP_NAME} is provided for internal operational use without warranties of any kind, either
        express or implied. {ORG_NAME} makes no guarantees about the tool's
        uptime, availability, accuracy of results, or fitness for any particular purpose beyond its
        stated authorized workflows. The tool relies on third-party APIs (Meta, Instagram) and their
        availability is subject to those platforms' own terms and conditions.
      </p>

      <h3>Limitation of Liability</h3>
      <p>
        To the extent permitted by applicable law, {ORG_NAME} shall not be
        liable for any indirect, incidental, or consequential damages arising from the use of
        {APP_NAME}. This includes but is not limited to data loss, business interruption, or
        failures in third-party API services.
      </p>

{contact_block("Questions about these terms")}

    </div>
  </main>

{footer()}"""


def deletion_html():
    return f"""{head("Data Deletion")}
{top_bar()}
{nav("Data Deletion")}

  <section class="page-header">
    <div class="inner">
      <h2>Data Deletion Instructions</h2>
      <div class="updated">Last updated: {LAST_UPDATED}</div>
    </div>
  </section>

  <main>
    <div class="inner">

      <p>
        If you want data associated with your Meta or Instagram account to be deleted from
        {APP_NAME}, follow the steps below. These instructions apply to data that {APP_NAME}
        has processed or stored in connection with its authorized workflows.
      </p>

      <h3>How to Request Deletion</h3>
      <ol class="step-list">
        <li>
          <strong>Send an email</strong> to
          <a href="mailto:{CONTACT_EMAIL}">{CONTACT_EMAIL}</a>
          with the subject line <strong>"Data Deletion Request"</strong>.
        </li>
        <li>
          <strong>Include your Meta or Instagram account identifier</strong> — this is typically
          the numeric user ID or scoped user ID associated with your account.
        </li>
        <li>
          <strong>Add any useful context</strong> such as your username, page name, or business
          account reference if available. This helps locate the correct records. Incomplete
          requests may take longer to process if follow-up is needed.
        </li>
        <li>
          <strong>Receive confirmation.</strong> Valid deletion requests will be reviewed and
          processed within a reasonable period. You may receive a confirmation email once
          the request has been completed.
        </li>
      </ol>

      <h3>What Happens After a Request</h3>
      <p>
        Once a valid deletion request is received, {ORG_NAME} will review
        it and remove the associated data from {APP_NAME}'s operational systems. Where technically
        feasible, data will be purged from backups within their standard retention cycle.
      </p>

      <h3>Exceptions</h3>
      <p>
        Some records may be retained even after a deletion request, where required for:
      </p>
      <ul>
        <li>Legal compliance and regulatory obligations</li>
        <li>Security incident response and prevention</li>
        <li>Fraud prevention and detection</li>
        <li>Rights enforcement on behalf of rights holders</li>
        <li>Internal and external audit requirements</li>
      </ul>
      <p>
        In these cases, retained data will continue to be handled in accordance with the
        <a href="privacy-policy.html">Privacy Policy</a> and will only be used for the specific
        purpose that justified its retention.
      </p>

{contact_block("Data deletion inquiries")}

    </div>
  </main>

{footer()}"""


# ---- Main ----

if __name__ == "__main__":
    files = {
        "index.html": index_html(),
        "privacy-policy.html": privacy_html(),
        "terms.html": terms_html(),
        "data-deletion.html": deletion_html(),
    }

    base_dir = os.path.dirname(os.path.abspath(__file__))

    for filename, content in files.items():
        filepath = os.path.join(base_dir, filename)
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(content)
        print(f"Wrote {filepath}")

    print("Done. All pages generated.")
