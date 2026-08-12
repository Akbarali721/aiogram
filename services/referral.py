import logging

logger = logging.getLogger(__name__)


def parse_start_param(raw: str | None) -> str | None:
    if not raw:
        return None
    value = raw.strip()
    return value or None


def parse_referral_code(start_param: str | None) -> str | None:
    if not start_param:
        return None
    if start_param.startswith("ref_"):
        return start_param[4:] or None
    if start_param.startswith("r_"):
        return start_param[2:] or None
    return None


async def handle_start_param(user_id: int, start_param: str | None) -> None:
    normalized = parse_start_param(start_param)
    referral = parse_referral_code(normalized)
    if normalized:
        logger.info(
            "User %s start_param=%s referral=%s",
            user_id,
            normalized,
            referral or "-",
        )
    else:
        logger.info("User %s start_param=direct", user_id)
