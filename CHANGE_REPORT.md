# CyberLord correction report

## Changes made

- CSRF protection is now enabled by default. It can only be turned off deliberately with `CYBERLORD_CSRF_ENABLED=false`; no monitoring or verification route bypasses it.
- HTML CSRF token injection now checks the response MIME type, and CSRF comparison handles missing session state safely.
- Domain-monitoring ownership proof still uses DNS TXT and now requires one TXT value to exactly match the stored, per-domain token. A TXT value that merely contains the token no longer verifies ownership.
- Dashboard AI and Tutor generate images only for an explicit creation/edit request. Discussing a diagram, analysing an uploaded image, or normal chat does not create an image.
- The image-generation endpoints also enforce explicit creation intent, preventing direct requests from bypassing chat behavior.
- Dashboard AI now answers site-navigation and feature questions through `site_features.py`, a code-maintained guide that describes implemented features and workflows without claiming unavailable capabilities.

## Verification

- Passed: `python -m pytest test_domain_verification_and_site_guide.py test_smart_image_generation.py` (9 tests).
- Passed: `python test_security_changes.py`.
- `python -m pytest` cannot serve as the complete suite because legacy `test_*.py` scripts execute and call `sys.exit()` during pytest collection. They also make state-changing requests without CSRF tokens, which is intentionally rejected after this security change.

## GitHub deployment

1. Create a new empty GitHub repository. Do not add a README, `.gitignore`, or license on GitHub.
2. Extract the release ZIP, open a terminal in the extracted project folder, then run:

   ```powershell
   git init
   git add .
   git commit -m "Secure ownership verification and AI behavior"
   git branch -M main
   git remote add origin https://github.com/YOUR-GITHUB-USERNAME/YOUR-REPOSITORY.git
   git push -u origin main
   ```

3. Replace both placeholders in the `git remote add` command with the repository shown by GitHub. Do not commit `.env`, API keys, database URLs, or payment secrets.

## Render deployment

1. In Render, choose **New +** then **Blueprint**, connect the GitHub repository, and select its `main` branch. Render will read `render.yaml` and create the web service plus `cyberlord-monitoring-worker`.
2. Set both services to the same persistent PostgreSQL `DATABASE_URL` and the same long random `SECRET_KEY`.
3. Keep `CYBERLORD_CSRF_ENABLED=true` on the web service. Do not set it to `false`.
4. Add only the integrations you use: `PAYSTACK_SECRET_KEY`, `RESEND_API_KEY`/`RESEND_FROM`, `GEMINI_API_KEY`, `GROQ_API_KEY`, Kali worker credentials, B2 credentials, and messaging credentials. Values belong in Render Environment, never GitHub.
5. For payments, set `PAYSTACK_ENABLED=true`, use a live `PAYSTACK_SECRET_KEY`, and configure the Paystack webhook as `https://YOUR-DOMAIN/payment/webhook`.
6. Deploy the Blueprint. Confirm the web service starts with `gunicorn app:app` and the worker starts with `python monitor_worker.py`.
7. Smoke-test: sign in, open Domain Monitoring, add a test domain, publish the displayed exact TXT token yourself, then click **Verify ownership**. Also test Dashboard AI normal chat, image analysis, one explicit image-creation request, and a site-guide question such as “How does Domain Monitoring work?”

No Cloudflare DNS records were changed by this work.
