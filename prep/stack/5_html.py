import re

class Match:
    def __init__(self):
        self.data = []

    def balance(self, str_inp):
        tags = re.findall(r'<(/?[\w]+)[^>]*>', str_inp)

        for tag in tags:
            if not tag.startswith('/'):
                self.data.append(tag)
            else:
                if not self.data or self.data.pop()!=tag[1:]:
                    print("Invalid HTML Tag")
                    return
        if not self.data:
            print("Valid")
            return
        else:
            print("Invalid")

html_code = """
<div>
    <p>Hello <b>World</b></p>
</div>
"""

m = Match()
m.balance(html_code)
