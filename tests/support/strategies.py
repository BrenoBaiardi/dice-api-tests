"""Geradores do Hypothesis para expressões válidas segundo RF1, RF2 e RNF1."""

from hypothesis import strategies as st

SEEDS = st.integers(min_value=0, max_value=2**53 - 1)


@st.composite
def dice_terms(draw: st.DrawFn, max_count: int, max_faces: int, allow_keep: bool) -> str:
    count = draw(st.integers(1, max_count))
    term = f"{count}d{draw(st.integers(1, max_faces))}"
    if allow_keep:
        keep = draw(st.sampled_from(["", "kh", "kl"]))
        if keep:
            term += keep + draw(st.sampled_from(["", str(draw(st.integers(1, count)))]))
    return term


@st.composite
def expressions(
    draw: st.DrawFn,
    max_terms: int = 4,
    max_count: int = 25,
    max_faces: int = 1000,
    max_constant: int = 1_000_000,
    allow_keep: bool = True,
) -> str:
    """Com os padrões: no máximo 100 dados e bem menos de 200 caracteres."""
    term = st.one_of(
        dice_terms(max_count, max_faces, allow_keep),
        st.integers(0, max_constant).map(str),
    )
    parts = [draw(term)]
    for _ in range(draw(st.integers(0, max_terms - 1))):
        parts.append(draw(st.sampled_from("+-")) + draw(term))
    return "".join(parts)
