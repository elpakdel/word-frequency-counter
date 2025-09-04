import string

# ایجاد جدول ترجمه برای حذف همه علائم دستوری
translator = str.maketrans('', '', string.punctuation)

try:
    # پایتون ۲
    name = raw_input('enter file:')
except NameError:
    # پایتون ۳
    name = input('enter file:')

handle=open(name)
counts=dict()
for line in handle:
    cleaned_line = line.translate(translator).lower()
    print(cleaned_line)
    words = cleaned_line.split()
    for word in words:
        counts[word]=counts.get(word,0)+1
bigcount=None
bigword=None
for word,count in counts.items():
    if bigcount is None or count>bigcount:
        bigword=word
        bigcount=count

print(bigword,bigcount)
