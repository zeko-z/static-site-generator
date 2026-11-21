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

class LeafNode(HTMLNode):
    def __init__(self, tag: str, value: str, props: dict = None):
        super().__init__(tag, value, None, props)

    def to_html(self):
        if self.value is None:
            raise ValueError
        
        if self.tag is None:
            return f"{self.value}"
        
        res = ""
        if self.props is None:
            res += f"<{self.tag}>{self.value}</{self.tag}>"
            return res
        
        res += f"<{self.tag}{self.props_to_html()}>{self.value}</{self.tag}>"
        return res

    def __repr__(self):
        return f"tag: {self.tag}, value: {self.value},props: {str(self.props)}"

class ParentNode(HTMLNode):
    def __init__(self, tag: str, children: list["LeafNode"], props: dict = None):
        super().__init__(tag, None, children, props)

    def to_html(self):
        if not self.tag:
            raise ValueError("No tag")

        if not self.children or self.children == []:
            raise ValueError("Childless")

        nodes_html = ''
        for child in self.children:
            nodes_html += child.to_html()

        nodes_props = self.props_to_html()

        return f'<{self.tag}{nodes_props}>{nodes_html}</{self.tag}>'

    def __repr__(self) -> str:
        return f"ParentNode({self.tag}, children: {self.children}, {self.props})"

