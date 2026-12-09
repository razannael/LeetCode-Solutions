class Solution:
    def eatenApples(self, apples: list[int], days: list[int]) -> int:
        # 1 represent a list of typles (start grow day, end frow day, apples available)
        apple_days=[(i,i+days[i],apples[i]) for i in range(len(days))]

        # Initializing variables
        day,ans,i=0,0,0
        max_day=max([x[1] for x in apple_days])
        min_heap=[]

        # 2. iterate over days
        while day <= max_day:
            
            # 3. push available intervals that cover current day
            while i<len(apple_days) and apple_days[i][0]<=day and apple_days[i][1] >= day:
                heappush(min_heap, (apple_days[i][1], apple_days[i][2]) )
                i+=1 # since apple_days is always increasing I track i pointer
            
            # 4. Pick the smallest interval to eat apple from
            # we prioritize interval that ends sooner, so we can eat apple from it
            while len(min_heap)>0:
                expired_day, left_apples=heappop(min_heap)
                if expired_day<=day:
                    # skip rotten apple (when day got ahead of interval end)
                    continue
                else:
                    ans+=1 # eat an apple
                    if left_apples-1 > 0 and expired_day > day+1:
                        # only push back same interval if there are apples still available to eat in the next day
                        heappush(min_heap, (expired_day,left_apples-1) ) # push remaining apples
                        
                    break # we allow to eat only one apple per day this is why we break
            
            day+=1 # moving days forward

        return ans



