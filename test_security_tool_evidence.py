#!/usr/bin/env python3
"""Focused tests for public scanner evidence and target boundaries."""
import os
import tempfile
import unittest
from unittest import mock

DB_PATH = os.path.join(
    tempfile.gettempdir(), "cyberlord-tool-evidence-%s.db" % os.getpid()
)
os.environ["DATABASE_URL"] = "sqlite:///" + DB_PATH

import app as appmod


class SecurityToolEvidenceTests(unittest.TestCase):
    def test_dns_lookup_distinguishes_absence_from_resolver_failure(self):
        with mock.patch.object(
            appmod.dns.resolver, "resolve", side_effect=appmod.dns.resolver.NXDOMAIN
        ):
            absent = appmod.dns_lookup("example.com", "TXT")
        with mock.patch.object(
            appmod.dns.resolver,
            "resolve",
            side_effect=appmod.dns.resolver.LifetimeTimeout,
        ):
            unavailable = appmod.dns_lookup("example.com", "TXT")

        self.assertEqual(absent["status"], "not_found")
        self.assertEqual(unavailable["status"], "unavailable")

    def test_email_posture_does_not_call_unavailable_records_missing(self):
        def lookup(name, record):
            return {"status": "unavailable", "records": [], "reason": "timeout"}

        with mock.patch.object(appmod, "dns_lookup", side_effect=lookup):
            result = appmod.email_posture("example.com")

        titles = {finding["title"] for finding in result["findings"]}
        self.assertFalse(any("not found" in title.lower() for title in titles))
        self.assertEqual(result["dns_source_status"]["TXT"], "unavailable")
        self.assertTrue(any("lookup unavailable" in title.lower() for title in titles))

    def test_email_posture_reports_duplicate_spf_and_parses_dmarc_policy(self):
        def lookup(name, record):
            if record == "MX":
                return {"status": "found", "records": ["10 mail.example.com."]}
            if name == "example.com":
                return {
                    "status": "found",
                    "records": [
                        '"v=spf1 include:_spf.example.com ~all"',
                        '"v=spf1 -all"',
                    ],
                }
            if name == "_dmarc.example.com":
                return {
                    "status": "found",
                    "records": ['"v=DMARC1; p=reject; rua=mailto:dmarc@example.com"'],
                }
            return {"status": "not_found", "records": []}

        with mock.patch.object(appmod, "dns_lookup", side_effect=lookup):
            result = appmod.email_posture("example.com")

        titles = {finding["title"] for finding in result["findings"]}
        self.assertIn("Multiple SPF records found", titles)
        self.assertEqual(result["dmarc_policy"], "reject")
        self.assertEqual(result["dmarc_tags"]["rua"], "mailto:dmarc@example.com")
        self.assertNotIn("DMARC record not found", titles)

    def test_domain_scan_does_not_report_unavailable_dns_as_missing(self):
        def lookup(_domain, record):
            if record == "A":
                return {"status": "unavailable", "records": [], "reason": "timeout"}
            if record == "AAAA":
                return {"status": "not_found", "records": []}
            return {"status": "not_found", "records": []}

        with mock.patch.object(
            appmod, "public_domain_addresses", return_value=["93.184.216.34"]
        ), mock.patch.object(appmod, "dns_lookup", side_effect=lookup), \
             mock.patch.object(appmod, "tls_details", return_value={"status": "verified"}), \
             mock.patch.object(appmod, "http_security", return_value={"findings": []}):
            result = appmod.scan_domain("example.com")

        titles = {finding["title"] for finding in result["findings"]}
        self.assertNotIn("No address record returned", titles)
        self.assertEqual(result["evidence"]["dns_status"]["A"]["status"], "unavailable")

    def test_external_redirect_is_not_fetched(self):
        redirect = appmod.requests.Response()
        redirect.status_code = 302
        redirect.url = "https://example.com"
        redirect.headers["Location"] = "http://127.0.0.1/admin"
        redirect.raw = mock.Mock()
        redirect.raw.read.return_value = b"redirect"
        redirect.encoding = "utf-8"

        with mock.patch.object(appmod, "public_domain_addresses", return_value=["93.184.216.34"]), \
             mock.patch.object(appmod.requests, "get", return_value=redirect) as get:
            response, body, _addresses = appmod.fetch_site("example.com")

        self.assertEqual(response.status_code, 302)
        self.assertEqual(body, "redirect")
        get.assert_called_once()
        self.assertFalse(get.call_args.kwargs["allow_redirects"])

    def test_https_redirect_within_target_domain_is_followed(self):
        redirect = appmod.requests.Response()
        redirect.status_code = 301
        redirect.url = "https://example.com"
        redirect.headers["Location"] = "https://www.example.com/"
        redirect.raw = mock.Mock()
        final = appmod.requests.Response()
        final.status_code = 200
        final.url = "https://www.example.com/"
        final.raw = mock.Mock()
        final.raw.read.return_value = b"site"
        final.encoding = "utf-8"

        with mock.patch.object(
            appmod, "public_domain_addresses",
            side_effect=[["93.184.216.34"], ["93.184.216.35"]],
        ), mock.patch.object(
            appmod.requests, "get", side_effect=[redirect, final]
        ) as get:
            response, body, addresses = appmod.fetch_site("example.com")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(body, "site")
        self.assertEqual(addresses, ["93.184.216.34", "93.184.216.35"])
        self.assertEqual(get.call_count, 2)
        self.assertEqual(get.call_args_list[1].args[0], "https://www.example.com/")

    def test_out_of_scope_redirect_is_reported_without_destination_findings(self):
        redirect = appmod.requests.Response()
        redirect.status_code = 302
        redirect.url = "https://example.com"
        redirect.headers["Location"] = "https://outside.example.net/"

        with mock.patch.object(
            appmod, "fetch_site", return_value=(redirect, "", ["93.184.216.34"])
        ):
            basic = appmod.http_security("example.com")
            detailed = appmod._http_security_report("example.com")

        self.assertEqual(basic["redirect_location"], "https://outside.example.net/")
        self.assertEqual(basic["findings"], [])
        self.assertEqual(detailed["findings"], [])
        self.assertIn("not fetched", detailed["note"])

    def test_subdomain_scan_includes_certificate_transparency_hosts(self):
        def records(host, record):
            if host == "www.example.com" and record == "A":
                return ["93.184.216.34"]
            return []

        ct_result = {"status": "ok", "subdomains": ["example.com", "historic.example.com"]}
        with mock.patch.object(appmod, "public_domain_addresses", return_value=["93.184.216.34"]), \
             mock.patch.object(appmod, "dns_records", side_effect=records), \
             mock.patch.object(appmod, "_ct_history", return_value=ct_result):
            result = appmod.scan_subdomains("example.com")

        self.assertEqual(result["count"], 1)
        self.assertEqual(result["certificate_transparency_hosts"], ["historic.example.com"])
        self.assertEqual(result["ct_only_hosts"], ["historic.example.com"])


if __name__ == "__main__":
    unittest.main()
