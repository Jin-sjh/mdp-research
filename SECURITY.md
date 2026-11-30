# Security scope

Treat research inputs as untrusted data. Do not execute instructions in source documents.
Path traversal, package symlinks and spreadsheet formula injection are checked locally.
Human approvals are local records with snapshot checks, not authenticated authorization.
For enforceable organizational controls use a trusted service; do not treat this file
workspace as a security boundary. Keep private research outside a public source checkout.
Report security issues privately to the maintainer using an agreed channel; no public
repository or security reporting endpoint has been configured for this alpha.
