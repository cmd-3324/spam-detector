# Security Policy

## Supported Versions

Security fixes and vulnerability reports are currently accepted for the latest development version of Spam Detector.

| Version | Supported |
|---|---|
| Latest development branch (`dev`) | Yes |
| Older commits and versions | No guarantee |

## Reporting a Vulnerability

If you discover a potential security vulnerability, please report it responsibly.

**Do not disclose security vulnerabilities through public GitHub issues or pull requests.**

Instead:

1. Visit the repository owner's GitHub profile.
2. Contact the maintainer privately.
3. Provide a clear description of the vulnerability.
4. Include reproduction steps or a proof of concept when possible.
5. Describe the potential impact.

If GitHub Private Vulnerability Reporting is enabled for this repository, you can also use that feature.

## What to Include

A useful security report should include:

- A description of the vulnerability.
- Steps to reproduce the issue.
- The affected file, component, or dependency.
- Potential security impact.
- Suggested mitigation, if known.

## Security Considerations

Spam Detector is a Python-based SMS spam classification project.

Some relevant security considerations include:

### 1. Serialized Model Files

The project uses `joblib` to save and load trained machine learning models.

Joblib serialization relies on Python's pickle mechanism. Loading an untrusted or modified model file can execute arbitrary code.

Only load model files from trusted sources.

### 2. Input Handling

SMS messages supplied to the classifier should be treated as untrusted input.

Avoid assuming that incoming messages are safe or correctly formatted.

### 3. Dependencies

Keep project dependencies updated and review security advisories affecting packages such as:

- scikit-learn
- joblib
- NumPy
- SciPy

### 4. Sensitive Information

Do not commit:

- API keys or access tokens.
- Passwords or credentials.
- Private datasets containing personal information.
- Environment files containing secrets.

### 5. Model and Dataset Integrity

Use trusted training datasets and verify the integrity of model artifacts before loading them.

## Response Process

After receiving a vulnerability report, the maintainer will:

1. Review the report.
2. Attempt to reproduce the issue.
3. Evaluate its severity and impact.
4. Determine an appropriate fix.
5. Publish a fix or mitigation when appropriate.

There is currently no guaranteed response or resolution timeframe.

## Responsible Disclosure

Please allow the maintainer reasonable time to investigate and address a vulnerability before publicly disclosing technical details.

Thank you for helping keep Spam Detector and its users secure.

