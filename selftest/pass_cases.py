"""Pass cases — PII-shaped values that must produce ZERO findings.

Every value here *looks* like PII but is deliberately invalid or used in
a context that the scanner should correctly reject.  Variable names are
chosen to avoid triggering field-name detectors.
"""

# Invalid 12-digit number — fails Verhoeff checksum (last digit changed)
bad_id_twelve = "499118893781"

# Invalid 16-digit number — fails Luhn checksum (last digit changed)
bad_card_sixteen = "4111111111111112"

# Invalid alphanumeric code — entity position char is 'Z', not valid
bad_code_ten = "ABCZF1234G"

# Placeholder values that should not trigger detectors
status = "NOT_AVAILABLE"
record_id = "PLACEHOLDER"

# A 12-digit number that starts with 0 (rejected by Verhoeff first-digit check)
zero_start_twelve = "012345678901"

# A number that's too short (11 digits)
short_number = "49911889378"
