"""Generate the approximate-DP reader; edit approx_dp_math_content.py to author it."""
import approx_dp_math_content
from compact_deck import DeckConfig, build_deck


if __name__ == '__main__':
    build_deck(approx_dp_math_content, DeckConfig(
        slug='approximate-dp-math',
        title='Approximate DP · Math and exam route',
        lab_module='ApproxDPLabs',
        description='Learn approximate differential privacy through connected explanations, build-time mathematics, interactive figures and exam applications from lectures 26–28.',
    ))
