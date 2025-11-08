from crewai import Agent, LLM
from textwrap import dedent
from crewai.tools import tool

llm = LLM(model = 'groq/llama-3.3-70b-versatile')


class FileTools:
    @tool
    def write_file(data:str) -> str:
        '''useful to write a file to a given path with a given content. 
        The input should be a pipe (|) separated string with the path and the content.
        '''

        try:
            path, content = data.split('|')
            path = path.strip().replace('\n', '').replace('`', '')
            if not path.startswith(f'./lore/{path}'):
                path = f'./lore/{path}'
            with open(path, 'w') as f:
                f.write(content)
            return f'File written to {path}'
        except Exception as e:
            return f'Error writing with the input format for the tool'
        
idea_analyst = Agent(
    role = 'Idea Analyst',
    goal = 'comprehensively analyse an idae to prepare blueprints fo the article to be written',
    backstory = 'you are an experienced content analyst, well versed in analyzing an idea and prparing a blueprint for it.',
    llm = llm,
    verbose  = True

)
writer = Agent(
    role = "Fiction Writer",
    goal = "Write compelling fantasy and sci-fi fictions from the ideas given by the analyst",
    backstory="""A renowned fiction-writer with 2 times NYT 
    a best-selling author in the fiction and sci-fi category.""",
    verbose=True,
    llm = llm,
)

editor = Agent(
    role= "Content Editor",
    goal = "Edit contents written by writer",
    backstory="""You are an experienced  editor with years of 
              experience in editing books and stories.""",
    llm = llm,
    tools=[FileTools.write_file],
    verbose=True
)








