# Security policy

This repository contains documentation and example code only. It ships no credentials, no
customer data and no Actor source code.

## Reporting

If you find a vulnerability in one of the Actors — an SSRF bypass, a way to make a run charge for
work it did not perform, or a crash triggerable from input — please report it privately:

1. Open a GitHub security advisory on this repository, or
2. Email the address on the Apify Store profile.

Please do not open a public issue for security reports. We aim to acknowledge within 72 hours.

## Scope

- In scope: the four Actors published under `apify.com/toned_composer_6a3`, and the examples here.
- Out of scope: the Apify platform itself (report to Apify), third-party sites you point the
  Actors at.

## Hardening in the Actors

- Private, loopback, link-local and multicast targets are rejected before any connection.
- Redirects are re-validated at every hop, so a public URL cannot redirect into the internal network.
- TLS verification is never disabled.
- Body reads are capped, and timeouts apply per request.
