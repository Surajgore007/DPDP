"""Flow taint cases — chained variable reassignment flowing to a sink.

The scanner's fallback flow tracer must detect the taint propagation
through variable renames to the logger sink.
"""

import logging

logger = logging.getLogger(__name__)


def process_user():
    """Original chain: 3 variables, 1 elif hop."""
    user_aadhaar = "499118893780"
    callkr = user_aadhaar
    kell = callkr
    logger.info(f"Processing user {kell}")


def process_user_agnostic():
    """Naming-agnostic chain: 3 variables, 1 elif hop.

    Tests whether the elif propagation branch works when intermediate
    variable names contain no PII keywords at all.
    """
    user_aadhaar = "499118893780"
    temp_val = user_aadhaar
    output_var = temp_val
    logger.info(f"Result: {output_var}")


def process_deep_chain():
    """4-hop chain with TWO consecutive elif propagations.

    step_a gets tainted via Branch-1 (RHS has PII keyword).
    step_b gets tainted via elif propagation (hop 1).
    step_c gets tainted via elif propagation (hop 2).
    logger.info receives step_c at the sink.
    """
    user_aadhaar = "499118893780"
    step_a = user_aadhaar
    step_b = step_a
    step_c = step_b
    logger.info(f"Deep chain: {step_c}")
