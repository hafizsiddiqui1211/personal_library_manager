# utils/validators.py  --  Input validation helpers (Utility Layer)
# Personal Library Manager v2.0  |  To-Be System


class ValidationError(Exception):
    """Raised when user input fails a validation rule."""
    pass


def validate_non_empty(value: str, field_name: str) -> str:
    """Ensure value is not blank and has at least 2 characters."""
    stripped = value.strip()
    if len(stripped) < 2:
        raise ValidationError(f'{field_name} must be at least 2 characters.')
    return stripped


def validate_year(year_str: str) -> int:
    """Parse year string to integer; enforce 1000–2100 range."""
    if not year_str.strip().isdigit():
        raise ValidationError('Year must be a numeric value (e.g. 2018).')
    year = int(year_str.strip())
    if not (1000 <= year <= 2100):
        raise ValidationError('Year must be between 1000 and 2100.')
    return year


def validate_read_status(value: str) -> bool:
    """Accept only yes/no input; return boolean."""
    v = value.strip().lower()
    if v not in ('yes', 'no'):
        raise ValidationError('Please enter yes or no.')
    return v == 'yes'


def prompt_validated(prompt: str, validate_fn, *args):
    """
    Repeatedly prompt the user until validate_fn succeeds.
    Prints a clear [ERROR] message and re-prompts on failure.
    """
    while True:
        raw = input(prompt)
        try:
            return validate_fn(raw, *args)
        except ValidationError as e:
            print(f'  [ERROR] {e}')
