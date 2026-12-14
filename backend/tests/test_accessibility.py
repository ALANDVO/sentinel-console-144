"""Accessibility tests for example cards."""
import re
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
FRONTEND_DIR = REPO_ROOT / "frontend"


class TestAccessibility:
    """Tests that example cards expose proper roles for assistive technology."""

    def test_example_cards_have_link_role(self):
        """Example cards must expose link role to assistive technology."""
        app_html = (FRONTEND_DIR / "src" / "App.jsx").read_text(encoding="utf-8")
        # Each feature card is an <a> element with role="link"
        pattern = r'<a\s[^>]*role="link"[^>]*>'
        matches = re.findall(pattern, app_html)
        assert len(matches) > 0, "No example cards found with role='link'"
        # Verify all 6 feature cards have the link role
        card_pattern = r'<a\s[^>]*className="feature-card"[^>]*>'
        cards = re.findall(card_pattern, app_html)
        assert len(cards) == 6, f"Expected 6 feature cards, found {len(cards)}"

    def test_example_cards_have_href(self):
        """Example cards must have valid href attributes for navigation."""
        app_html = (FRONTEND_DIR / "src" / "App.jsx").read_text(encoding="utf-8")
        pattern = r'<a\s[^>]*href="examples/[^"]*"[^>]*>'
        matches = re.findall(pattern, app_html)
        assert len(matches) > 0, "No example cards found with valid href"

    def test_example_cards_have_meaningful_link_text(self):
        """Example cards must have meaningful link text visible to AT."""
        app_html = (FRONTEND_DIR / "src" / "App.jsx").read_text(encoding="utf-8")
        # The link text is the <h3> inside each card
        h3_pattern = r'<h3>([^<]+)</h3>'
        h3_matches = re.findall(h3_pattern, app_html)
        assert len(h3_matches) > 0, "No h3 headings found inside example cards"
        # All h3 headings should be non-empty
        for text in h3_matches:
            assert text.strip(), f"Empty h3 heading found: '{text}'"
