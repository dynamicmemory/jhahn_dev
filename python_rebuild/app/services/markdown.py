import markdown 


def render_markdown(content):
    """ Renders a markdown file """

    return markdown.markdown(content, extensions=["extra", "fenced_code", "tables"])

