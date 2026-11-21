class HTMLNode:
    def __init__(self, tag: str = None, value: str = None, children: list = None, props: dict = None):
        self.tag = tag
        self.value = value
        self.children = children
        self.props = props

    def to_html(self):
        raise NotImplementedError("Childless")

    def props_to_html(self):
        if self.props is None:
            return ''
        res = ''
        for key in self.props:
            res += f' {key}="{self.props[key]}"'
        return res

    def __eq__(self, other):
        if not isinstance(other, HTMLNode):
            return NotImplemented

        return self.tag == other.tag and self.value == other.value and self.children == other.children and self.props == other.props

    def __repr__(self):
        return f"tag: {self.tag}, value: {self.value}, children: {self.children}, props: {str(self.props)}"

