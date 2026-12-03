import os
import glob
import subprocess

import requests

API_URL = 'https://ollama.com/api/chat'
MODEL = 'gpt-oss:120b'
HEADERS = {'Authorization': 'Bearer ' + os.environ['OLLAMA_API_KEY']}

def list_files(path):
    try:
        return '\n'.join(os.listdir(path))
    except Exception as e:
        return f"Error: {e}"

list_files_tool = {
    "type": "function",
    "function": {
        "name": "list_files",
        "description": "Use this when the user wants to list files from a specified folder.",
        "parameters": {
            "type": "object",
            "properties": {
                "path": {"type": "string", "description": "the path of the folder to list the files from."}
            },
            "required": ["path"]
        }
    }
}

def read_file(path):
    try:
        with open(path) as f:
            return f.read()
    except Exception as e:
        return f"Error: {e}"

read_file_tool = {
    "type": "function",
    "function": {
        "name": "read_file",
        "description": "Use this when the user wants read a file.",
        "parameters": {
            "type": 'object',
            'properties': {
                'path': {'type': 'string', 'description': 'The path of the file to read.'}
            },
            'required': ['path']
        }
    }
}

write_file_tool = {
    "type": "function",
    "function": {
        "name": "write_file",
        "description": "write a text file to the Final_Project_Outputs folder.",
        "parameters": {
            "type": "object",
            "properties": {
                "path": {"type": "string", "description": "the full path and filename of the output file."},
                "content": {"type": "string", "description": "the complete contents of the file."}
            },
            "required": ["path", "content"]
        }
    }
}

run_python_tool = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Run a python file",
        "parameters": {
            "type": "object",
            "properties": {
                "path": {"type": "string", "description": "The path of the python file to run"},
            },
            "required": ["path"]
        }
    }
}

def agent(messages):
    tools = [list_files_tool, read_file_tool, write_file_tool, run_python_tool]

    payload = {
        "model": "gpt-oss:120b",
        "messages": messages,
        "stream": False,
        "tools": tools
    }
    response = requests.post(
        API_URL,
        headers=HEADERS,
        json=payload,
        timeout=300,
    )
    response.raise_for_status()
    data = response.json()
    message = data["message"]
    return message

tool_called = True
messages = [
    {"role": "user", 
    #  This is the prompt asking the AI to do something with the tools available.
    "content": f"""
    Must complete the following tasks in order:
    1. Run agent_project_sl_generate.py python code.
    2. After running agent_project_sl_generate.py python code verify AI_L1_sl.txt file is in the Final_Project_Outputs folder.
    3. If AI_L1_sl.txt file is verified in the Final_Project_Outputs folder run agent_project_compare_generate.py python code.
    4. If AI_L1_sl.txt file is not verified in the Final_Project_Outputs folder repeat step 1.
    5. After running agent_project_compare_generate.py python code verify AI_sl_comparison.txt file is in the Final_Project_Outputs folder.
    6. If AI_sl_comparison.txt file is not in the Final_Project_Outputs folder repeat step 3.
    """
     }
]
while tool_called:
    message = agent(messages)
    print(message)
    tool_called = "tool_calls" in message

    if tool_called:
        print("tool called!")
        tool_calls = message["tool_calls"]
        tool_call = tool_calls[0]

        function_name = tool_call["function"]["name"]
        function_arguments = tool_call["function"]["arguments"]

        if function_name == "list_files":
            path = "."
            if "path" in function_arguments:
                path = function_arguments["path"]
            print(f"arguments for list_files: {path}")
            files = glob.glob(f"{path}/*")
            output = files
            print(files)

        if function_name == "read_file":
            path = function_arguments["path"]
            with open(path, "r", encoding="cp1252") as f:
                file_content = f.read()
            output = file_content

        if function_name == "write_file":
            path = function_arguments["path"]
            content = function_arguments["content"]
            with open(path, "w") as f:
                f.write(content)

            output = f"File written to {path} with content: {content}"

        if function_name == "run_python_file":
            path = function_arguments["path"]
            # Run the command and capture output
            result = subprocess.run(['python', path], capture_output=True, text=True, check=True)
            # Access the captured stdout
            output = f"output of python {path}: {result}"
        
        tool_message = {
            "role": "tool",
            "content": f"The output of tool {function_name} is: {output}"
        }
        messages.append(tool_message)
    else:
        ai_message = {
            "role":  message["role"],
            "content": message["content"]
        }
        messages.append(ai_message)

last_message = messages[-1]
import pprint
printer = pprint.pprint

printer(messages)
