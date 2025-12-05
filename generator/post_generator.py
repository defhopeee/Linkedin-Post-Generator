import random

class LinkedInPostGenerator:
    def __init__(self):
        self.intros = [
            "💡 {idea} can transform your marketing strategy!",
            "🔥 {idea} is a game-changer for marketers!",
            "🚀 Boost your results with {idea}!"
        ]
        self.tips = [
            "Always test multiple approaches.",
            "Engage with comments to boost reach.",
            "Track performance and adjust accordingly.",
            "Focus on value, not just promotion.",
            "Consistency is key!"
        ]
        self.hashtags = [
            "#Marketing", "#AI", "#Growth", "#SocialMedia", "#ContentMarketing"
        ]

    def generate_post(self, idea: str):
        intro = random.choice(self.intros).format(idea=idea)
        tip = random.choice(self.tips)
        hashtags = " ".join(random.sample(self.hashtags, 3))
        return f"{intro} Tip: {tip} {hashtags}"

    def generate_multiple_posts(self, idea: str, count: int = 3):
        return [self.generate_post(idea) for _ in range(count)]
