def find_mismatch(s1, s2):
    cnt, lst1, lst2 = 0, [], []
    for i in s1.lower():
        lst1.append(i)
    for i in s2.lower():
        lst2.append(i)
    if s1.lower() == s2.lower():
        return 0
    if len(s1) == len(s2):
        for i in range(len(s1)):
            if lst1[i] != lst2[i]:
                cnt += 1
        if cnt == 1:
            return 1
        if cnt >= 2:
            return 2
    else:
        return 2


def single_insert_or_delete(m, n):
    mlist, nlist = [], []
    for i in m.lower():
        mlist.append(i)
    for i in n.lower():
        nlist.append(i)
    if len(m) == len(n):
        for i in range(len(m)):
            if mlist[i] != nlist[i]:
                return 2
        return 0
    if abs(len(m) - len(n)) == 1:
        for t in range(10):
            for i in mlist:
                for j in nlist:
                    if i == j:
                        try:
                            mlist.remove(i)
                            nlist.remove(j)
                        except Exception:
                            continue
        if abs(len(mlist) - len(nlist)) and (len(mlist) == 0 or len(nlist) == 0) == 1:
            return 1
        return 2
    if abs(len(m) - len(n)) != 0 and abs(len(m) - len(n)) != 1:
        return 2


def spelling_corrector(string, lst):
    words, word_list, s = string.lower().split(), [], ''
    for i in lst:
        word_list.append(i.lower())
    for i in range(len(words)):
        for j in word_list:
            if not len(words[i])<3 and ( find_mismatch(words[i], j) == 1 or single_insert_or_delete(words[i], j) == 1):
                words[i] = j
    for i in words:
        s += i
        s += ' '
    return s

print(spelling_corrector('Thes is the Firs cas', ['that', 'it','First', 'case', 'car']))
print(spelling_corrector('programing is fan and eesy', ['programming', 'this', 'fun', 'easy', 'book']))
print(spelling_corrector('Thes is vary essy', ['this', 'is', 'very', 'very', 'easy']))
print(spelling_corrector('Wee lpve Pythen', ['we', 'Live', 'In', 'Python']))

s1=input()
s2=input()
print(spelling_corrector(s1,[s2]))