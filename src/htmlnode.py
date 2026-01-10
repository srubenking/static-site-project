class HTMLNode():
    def __init__(self, tag=None, value=None, children=None, props=None) -> None:
        self.tag = tag
        self.value = value
        self.children = children
        self.props = props
    
    def to_html(self):
        raise NotImplementedError
    
    def props_to_html(self) -> str:
        formatted = ""
        if self.props is None or self.props == {}:
            return formatted
        
        for key in self.props:
            if list(self.props).index(key) == len(self.props) - 1:
                formatted += f'{key}="{self.props[key]}"'
            else:
                formatted += f'{key}="{self.props[key]}" '
        
        return formatted
    
    def __eq__(self, other) -> bool:
        if (
            self.tag == other.tag and
            self.value == other.value and
            self.children == other.children and
            self.props == other.props
        ):
            return True       
        return False

    def __repr__(self) -> str:
        return f"HTMLNode({self.tag}, {self.value}, {self.children}, {self.props})"

class LeafNode(HTMLNode):
    def __init__(self, tag, value, props=None):
        super().__init__()
        self.tag = tag
        self.value = value
        self.props = props
    
    def to_html(self):
        if self.value is None:
            raise ValueError
        if self.tag is None:
            return self.value
        
        if self.props is None or self.props == {}:
            render = f'<{self.tag}>{self.value}</{self.tag}>'
        else:
            html_props = self.props_to_html()
            render = f'<{self.tag} {html_props}>{self.value}</{self.tag}>'

        return render

    def __repr__(self) -> str:
        return f"LeafNode({self.tag}, {self.value}, {self.props})"

class ParentNode(HTMLNode):
    def __init__(self, tag, children, props=None) -> None:
        super().__init__(tag, children, props)
        self.tag = tag
        self.children = children
        self.props = props
    
    def to_html(self):
        if self.tag is None:
            raise ValueError("tag missing")
        if self.children is None or self.children == []:
            raise ValueError("children missing")
        
        children_html = ""
        for child in self.children:
            children_html += child.to_html()

        if self.props is None or self.props == {}:
            render = f'<{self.tag}>{children_html}</{self.tag}>'
        else:
            html_props = self.props_to_html()
            render = f'<{self.tag} {html_props}>{children_html}</{self.tag}>'
        
        return render