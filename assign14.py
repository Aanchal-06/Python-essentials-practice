class User:
    def __init__(self, username, bio):
        self.username = username
        self.bio = bio
        self.followers = 0
        self.posts = []

    def add_post(self, post):
        self.posts.append(post)

    def follow(self, other_user):
        other_user.followers += 1

    def update_bio(self, new_bio):
        self.bio = new_bio

    def display_profile(self):
        print("Username:", self.username)
        print("Bio:", self.bio)
        print("Followers:", self.followers)
        print("Posts:")
        for p in self.posts:
            print("-", p)


# Using the class
user1 = User("aanchal", "Learner & Explorer")
user2 = User("rohan", "Tech lover")

user1.add_post("Hello world!")
user1.add_post("My second post!")

user2.follow(user1)  # Rohan follows Aanchal
user1.update_bio("Python Programmer")

user1.display_profile()
print("------------------")
user2.display_profile()