

class HTMLNode:


    def __init__(self, tag = None, value = None, children = None, props = None):
        self.tag = tag
        self.value = value
        self.children = children
        self.props = props



    def to_html(self):
        raise NotImplementedError("to_html method not implemented")


    def props_to_html(self):
        result = ""
        if self.props == None:
            return result

        for key, value in self.props.items():
            result += f' {key}="{value}"'
        return result


    def __repr__(self):
        return f"HTMLNode({self.tag}, {self.value}, children: {self.children}, {self.props})"



class LeafNode(HTMLNode):

    def __init__(self, tag, value, props=None):
        super().__init__(tag=tag,value = value,props = props)



    def to_html(self):
        if self.value is None:
            raise ValueError("Leaf nodes must have a value")
        if self.tag is None:
            return f"{self.value}"


        return f"<{self.tag}{self.props_to_html()}>{self.value}</{self.tag}>"



    def __repr__(self):
        return f"LeafNode({self.tag}, {self.value}, {self.props})"




class ParentNode(HTMLNode):
    def __init__(self, tag,children,props=None):
        super().__init__(tag,None,children,props)

    def to_html(self):
        if self.tag is None:
            raise ValueError("Must have a tag")
        if self.children is None:
            raise ValueError("Must have a children")

        result = ""
        for children in self.children:
            result += children.to_html()

        return  f"<{self.tag}{self.props_to_html()}>{result}</{self.tag}>"
