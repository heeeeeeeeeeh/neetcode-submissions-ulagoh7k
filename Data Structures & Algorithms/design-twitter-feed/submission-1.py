class Twitter:

    def __init__(self):
        self.followMap = defaultdict(set)
        self.count = 0
        self.posts = defaultdict(lambda : deque(maxlen=10))
        

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.posts[userId].appendleft((self.count, tweetId))
        self.count += 1
        

    def getNewsFeed(self, userId: int) -> List[int]:
        posts = [self.posts[id] for id in {userId} | self.followMap[userId]]
        mergedList = heapq.merge(*posts, reverse=True)
        return [tweetId for _, tweetId in islice(mergedList, 10)]

    def follow(self, followerId: int, followeeId: int) -> None:
        if followeeId not in self.followMap[followerId]:
            self.followMap[followerId].add(followeeId)
        

    def unfollow(self, followerId: int, followeeId: int) -> None:
        self.followMap[followerId].discard(followeeId)
