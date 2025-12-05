from generator.post_generator import LinkedInPostGenerator


def main():
    idea = input("Enter your post idea: ")
    generator = LinkedInPostGenerator()

    count = input("How many posts do you want? (default 3): ")
    count = int(count) if count.isdigit() else 3

    posts = generator.generate_multiple_posts(idea, count)

    print("\nGenerated LinkedIn Posts:\n")
    for i, post in enumerate(posts, 1):
        print(f"{i}. {post}\n")


if __name__ == "__main__":
    main()
