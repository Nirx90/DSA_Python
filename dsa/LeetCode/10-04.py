def deckRevealedIncreasing(deck):
    """
    :type deck: List[int]
    :rtype: List[int]
    """
    res = []
    ln = len(deck)
    for i in range(ln-1):
        res.append(deck.pop(0))
        deck.append(deck.pop(0))
        # print(deck)
    res.append(deck.pop(0))

    # deck.sort()
    # mid = ln//2
    # deck1 = deck[:mid+1]
    # deck2 = deck[mid+1:]
    # print(deck1)
    # print(deck2)
    # for i in range(len(deck2)):
    #     res.append(deck1[i])
    #     res.append(deck2[i])


    print(res)

# deckRevealedIncreasing([17,13,11,2,3,5,7,15])
# deckRevealedIncreasing([2,13,3,11,5,17,7])
deckRevealedIncreasing([2, 19, 3, 35, 5, 21, 7, 29, 9, 23, 11, 33, 13, 25, 15, 31, 17, 27])
# deckRevealedIncreasing([2,11,3,7,5])

#[2,13,3,11,5,17,7]
#2 [3,11,5,17,7,13]
#3 [5,17,7,13,11]



from collections import deque


def deckRevealedIncreasing(deck):
    n = len(deck)
    deck.sort()
    st = deque()
    st.append(deck[n - 1])
    for i in range(n - 2, -1, -1):
        st.appendleft(st.pop())
        st.appendleft(deck[i])
    revealed = []
    while st:
        revealed.append(st.popleft())
    return revealed

print(deckRevealedIncreasing([2,29,3,35,5,21,7,19,9,13,11,31,23,25,15,33,17,27]))