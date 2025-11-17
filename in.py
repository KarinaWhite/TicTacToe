text = "12435514234 ERROR index: big_terrible_mistake message: Ай, случилася беда!"
template = 'message: '
if template in text:
    index = text.index(template)
    print(text[index + len(template):])