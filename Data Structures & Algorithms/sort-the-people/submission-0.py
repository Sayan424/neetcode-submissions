class Solution:
    def sortPeople(self, names: List[str], heights: List[int]) -> List[str]:
        dict1 = {}
        for i in range(len(names)):
            dict1[heights[i]] = names[i]
        sorted_items = sorted(dict1.items(), key = lambda item: item[0], reverse = True) #item: item[0]. dict1.items() returns a tuple (key, value) and we want to sort by keys here
        print(sorted_items)
        return [i for _, i in sorted_items]