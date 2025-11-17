text = "5423534 lajksdfij;jhh абракадабра dfasdfs9d6f7686"
template = 'message: '
index = text.find(template)
if index != -1:
    print(text[index + len(template):])