"""Fail cases — valid, checksum-passing fake PII that MUST be detected.

Every value here is structurally and algorithmically valid PII.  The
scanner must detect these and show validator_confirmed for entries that
have a configured validator.
"""

# Verhoeff-valid fake government ID (12-digit)
user_aadhaar = "499118893780"

# Valid-format tax document code (entity type 'P' for Personal)
user_pan = "ABCPF1234G"

# Luhn-valid test card number
user_card = "4111111111111111"

# VPA pattern — needs context keyword nearby
# Payment identifier for UPI transaction
upi_id = "testuser@okhdfcbank"

# Valid email
user_email = "patient@example.com"

# Date of birth — field_name pattern match
date_of_birth = "1990-05-15"
