# statusCheck

Static policy site for the **statusCheck** Meta Developer App, operated by **Copyright Integrity International**.

## Files

| File | Purpose |
|---|---|
| `index.html` | Home page |
| `privacy-policy.html` | Privacy Policy |
| `terms.html` | Terms of Service |
| `data-deletion.html` | User Data Deletion Instructions |
| `style.css` | Stylesheet |
| `script.js` | Minimal JavaScript (footer year) |
| `generate_pages.py` | Optional helper to regenerate HTML files locally |

## GitHub Pages Setup

1. Create a **public** GitHub repository named `statuscheck`.
2. Upload all files to the repository root.
3. Go to **Settings > Pages**.
4. **Source:** Deploy from a branch.
5. **Branch:** `main`.
6. **Folder:** `/ (root)`.
7. Click **Save**.

After deployment, the site will be available at:

| Page | URL |
|---|---|
| Home | `https://USERNAME.github.io/statuscheck/` |
| Privacy Policy | `https://USERNAME.github.io/statuscheck/privacy-policy.html` |
| Terms of Service | `https://USERNAME.github.io/statuscheck/terms.html` |
| Data Deletion | `https://USERNAME.github.io/statuscheck/data-deletion.html` |

Replace `USERNAME` with your GitHub username.

## Meta App Dashboard Values

| Field | Value |
|---|---|
| Display name | `statusCheck` |
| App domains | `USERNAME.github.io` |
| Privacy Policy URL | `https://USERNAME.github.io/statuscheck/privacy-policy.html` |
| Terms of Service URL | `https://USERNAME.github.io/statuscheck/terms.html` |
| User Data Deletion | Data deletion instructions URL |
| User Data Deletion URL | `https://USERNAME.github.io/statuscheck/data-deletion.html` |

## Optional: Generate Pages Locally

Run the helper script to regenerate the HTML files from simple text variables:

```bash
python3 generate_pages.py
```

This will overwrite the HTML files in the current directory. The site still works as plain static HTML on GitHub Pages — the Python script is not required for deployment.

## Notes

- No backend, no database, no cookies, no analytics, no tracking.
- Do not store App ID, App Secret, access tokens, API keys, or private credentials in this repository.
