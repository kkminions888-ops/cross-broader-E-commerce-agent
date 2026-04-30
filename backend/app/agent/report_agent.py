from dataclasses import dataclass

from app.models.product_snapshot import ProductSnapshot
from app.providers.demo_dataset import get_demo_report_blueprint


@dataclass(frozen=True)
class ReportHeroProduct:
    id: str
    title: str
    platform: str
    price: float | None
    currency: str | None
    note: str | None


@dataclass(frozen=True)
class ReportDraft:
    report_status: str
    confirmed_candidate_count: int
    summary_points: list[str]
    risk_flags: list[str]
    owner_signals: list[str]
    hero_products: list[ReportHeroProduct]


def build_mock_report_for_candidates(
    user_query: str,
    candidates: list[ProductSnapshot],
) -> ReportDraft:
    blueprint = get_demo_report_blueprint(user_query)
    included_candidates = [candidate for candidate in candidates if candidate.included]
    hero_candidates = included_candidates[:2]

    owner_signals = [
        signal
        for signal in [
            f"{candidate.title}: {candidate.user_note}"
            for candidate in included_candidates
            if candidate.user_note
        ]
    ]
    if not owner_signals:
        owner_signals = list(blueprint.owner_signals)

    summary_points = list(blueprint.summary_points)
    if hero_candidates:
        summary_points.append(
            f"Top retained candidate: {hero_candidates[0].title} on {hero_candidates[0].platform}."
        )

    risk_flags = list(blueprint.risk_flags)
    if any(candidate.user_note and "basic" in candidate.user_note.lower() for candidate in candidates):
        risk_flags.append("Some variants were excluded as too generic and may reduce differentiation.")

    hero_products = [
        ReportHeroProduct(
            id=candidate.id,
            title=candidate.title,
            platform=candidate.platform,
            price=candidate.price,
            currency=candidate.currency,
            note=candidate.user_note,
        )
        for candidate in hero_candidates
    ]

    return ReportDraft(
        report_status="completed",
        confirmed_candidate_count=len(included_candidates),
        summary_points=summary_points,
        risk_flags=risk_flags,
        owner_signals=owner_signals,
        hero_products=hero_products,
    )
