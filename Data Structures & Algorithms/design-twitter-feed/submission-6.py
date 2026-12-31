class Twitter:

    def __init__(self):
        '''
        tweet : {
            userid: ( time, tweetId)[]
        }
        users: {
            id : set(userId[])}}
        '''
        self.time = 0
        self.tweets = defaultdict(list)
        self.users = defaultdict(set)
    

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.tweets[userId].append((self.time, tweetId))
        self.time -= 1
        
        
    def getNewsFeed(self, userId: int) -> List[int]:
        res = []
        heap = []
        self.users[userId].add(userId)
        for followingId in self.users[userId]:
            if followingId in self.tweets:
                index = len(self.tweets[followingId]) - 1
                time, tweetId = self.tweets[followingId][index]
                heapq.heappush(heap, (time, tweetId,followingId, index-1))
        
        while heap and len(res) < 10:
            time, tweetId, userId, index =  heapq.heappop(heap)
            res.append(tweetId)
            if index >= 0:
                time, tweetId = self.tweets[userId][index]
                heapq.heappush(heap, (time, tweetId,userId, index-1))
        
        return res



        
      

    def follow(self, followerId: int, followeeId: int) -> None:
        self.users[followerId].add(followeeId)
        

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followeeId in self.users[followerId]:
            self.users[followerId].remove(followeeId)
        
