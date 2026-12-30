class Twitter:

    def __init__(self):
        '''
        tweet : {
            id: string,
            userId: string
        }
        users: id : {
            followers: set(user.id[])
            following: set(user.id[])
        }
        '''
        self.tweets = [] # list of tweet ids
        self.users = {} # array of user ids
    
    def _createUser(self, userId):
        self.users[userId] = {
                'followers': set(),
                'following': set()
            }

    def postTweet(self, userId: int, tweetId: int) -> None:
        if userId not in self.users:
            self._createUser(userId)
        self.tweets.append({'id': tweetId, 'userId':userId})
        

    def getNewsFeed(self, userId: int) -> List[int]:
        feed = []

        if userId not in self.users:
           return []

        for i in range(len(self.tweets)-1, -1, -1):
            tweet = self.tweets[i]
            userMeta = self.users[userId]

            if userId == tweet['userId'] or tweet['userId'] in userMeta['following']:
                feed.append(tweet['id'])
            if len(feed) == 10:
                break
        return feed

        

    def follow(self, followerId: int, followeeId: int) -> None:
        if followerId == followeeId:
            raise ValueError("A User can't follow themselves")
        
        if followerId not in self.users:
            self._createUser(followerId)
        if followeeId not in self.users:
            self._createUser(followeeId)

        followerMeta = self.users[followerId]
        followeeMeta = self.users[followeeId]

        followerMeta['following'].add(followeeId)
        followeeMeta['followers'].add(followerId)
        

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followerId == followeeId:
            raise ValueError("A User can't unfollow themselves")
        
        if followerId not in self.users or followeeId not in self.users:
            raise ValueError("Follower or followee not an existing user")

        followerMeta = self.users[followerId]
        followeeMeta = self.users[followeeId]

        if followeeId in followerMeta['following']:
            followerMeta['following'].remove(followeeId)
        if followerId in followeeMeta['following']:
            followeeMeta['followers'].remove(followerId)
        
