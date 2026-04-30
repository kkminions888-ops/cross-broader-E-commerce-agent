from dataclasses import dataclass


@dataclass(frozen=True)
class DemoCandidate:
    platform: str
    url: str
    title: str
    price: float
    currency: str
    rating: float
    review_count: int
    image_url: str
    description: str
    extraction_confidence: float
    included: bool = True


@dataclass(frozen=True)
class DemoReportBlueprint:
    summary_points: list[str]
    risk_flags: list[str]
    owner_signals: list[str]


DEMO_DATASETS: dict[str, list[DemoCandidate]] = {
    "toddler boys pants": [
        DemoCandidate(
            platform="Amazon",
            url="https://example.com/toddler-joggers-1",
            title="Toddler Boys Soft Fleece Jogger Pants",
            price=18.99,
            currency="USD",
            rating=4.6,
            review_count=821,
            image_url="https://images.example.com/toddler-joggers-1.jpg",
            description="Warm toddler joggers with elastic waistband and multi-pack color variants.",
            extraction_confidence=0.92,
        ),
        DemoCandidate(
            platform="Walmart",
            url="https://example.com/toddler-cargo-pants-2",
            title="Boys Pull-On Cargo Pants 2T-5T",
            price=16.48,
            currency="USD",
            rating=4.4,
            review_count=276,
            image_url="https://images.example.com/toddler-cargo-pants-2.jpg",
            description="Pull-on cargo pants with reinforced knees and neutral earth-tone palette.",
            extraction_confidence=0.88,
        ),
        DemoCandidate(
            platform="Target",
            url="https://example.com/toddler-knit-pants-3",
            title="Toddler Knit Adventure Pants",
            price=14.0,
            currency="USD",
            rating=4.7,
            review_count=133,
            image_url="https://images.example.com/toddler-knit-pants-3.jpg",
            description="Lightweight knit pants with travel-friendly stretch and easy-care fabric.",
            extraction_confidence=0.9,
        ),
    ],
    "girls summer dress": [
        DemoCandidate(
            platform="Amazon",
            url="https://example.com/girls-summer-dress-1",
            title="Girls Ruffle Sleeve Floral Summer Dress",
            price=22.99,
            currency="USD",
            rating=4.8,
            review_count=592,
            image_url="https://images.example.com/girls-summer-dress-1.jpg",
            description="Tiered floral dress with ruffle sleeves and bright resort-style prints.",
            extraction_confidence=0.94,
        ),
        DemoCandidate(
            platform="Target",
            url="https://example.com/girls-cotton-dress-2",
            title="Girls Smocked Cotton Sundress",
            price=19.5,
            currency="USD",
            rating=4.5,
            review_count=201,
            image_url="https://images.example.com/girls-cotton-dress-2.jpg",
            description="Smocked bodice dress with cotton fabric and pastel seasonal colors.",
            extraction_confidence=0.9,
        ),
        DemoCandidate(
            platform="Walmart",
            url="https://example.com/girls-tiered-dress-3",
            title="Girls Tiered Casual Beach Dress",
            price=17.97,
            currency="USD",
            rating=4.3,
            review_count=167,
            image_url="https://images.example.com/girls-tiered-dress-3.jpg",
            description="Tiered casual summer dress with beachwear styling and easy sizing range.",
            extraction_confidence=0.87,
        ),
    ],
}

DEMO_REPORT_BLUEPRINTS: dict[str, DemoReportBlueprint] = {
    "toddler boys pants": DemoReportBlueprint(
        summary_points=[
            "Demand leans toward comfort-led basics with durable materials and easy sizing.",
            "Elastic waist and fleece or knit fabric appear repeatedly across retained candidates.",
        ],
        risk_flags=[
            "Price competition is tight in toddler basics, so differentiation needs fabric or bundle strategy.",
        ],
        owner_signals=[
            "No manual notes were added yet, so this draft leans on the demo dataset only.",
        ],
    ),
    "girls summer dress": DemoReportBlueprint(
        summary_points=[
            "The strongest retained direction combines floral styling with lightweight seasonal fabric.",
            "Ruffle sleeves, smocking, and bright prints show up as repeatable merchandising hooks.",
        ],
        risk_flags=[
            "Trend-heavy summer prints can age quickly, so replenishment windows should stay short.",
        ],
        owner_signals=[
            "Owner signals were not added, so this draft uses the default demo interpretation.",
        ],
    ),
}


def get_demo_candidates(user_query: str) -> list[DemoCandidate]:
    normalized_query = user_query.strip().lower()
    return DEMO_DATASETS.get(normalized_query) or DEMO_DATASETS["toddler boys pants"]


def get_demo_report_blueprint(user_query: str) -> DemoReportBlueprint:
    normalized_query = user_query.strip().lower()
    return DEMO_REPORT_BLUEPRINTS.get(normalized_query) or DEMO_REPORT_BLUEPRINTS["toddler boys pants"]
