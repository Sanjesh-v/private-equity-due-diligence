def enterprise_value(
        ebitda,
        multiple=12):

    return ebitda * multiple


def moic(
        exit_value,
        entry_value):

    return round(
        exit_value / entry_value,
        2
    )


def irr(
        entry_value,
        exit_value,
        years=5):

    return round(
        (
            (exit_value / entry_value)
            ** (1 / years)
            - 1
        ) * 100,
        2
    )

def recommendation(
        irr_value):

    if irr_value >= 15:
        return "ACQUIRE"

    return "DO NOT ACQUIRE"