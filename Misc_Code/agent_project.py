import os
import glob
import subprocess

import requests

API_URL = 'https://ollama.com/api/chat'
MODEL = 'gpt-oss:20b'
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

def agent(messages):
    tools = [list_files_tool, read_file_tool, write_file_tool]

    payload = {
        "model": "gpt-oss:20b",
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

Complete the following tasks:
    
    Must Use the files in the Final_Project_Documents folder to determine whether a given beneficiary qualifies for a U.S. L-1 nonimmigrant visa and, if so, which L-1 category the applicant qualifies under. 
   
    After determining what L-1 category the beneficiary qualifies for must generate a support letter explaining why they qualify under that category based on the template_L1_sl.txt file in the Final_Project_Documents folder and the following parameters: 
        - Must only use information provided in the Final_Project_Documents folder. 
        - Do not ever use information in the Final_Project_Comparison folder.
        - Replace any placeholders with relevant information gathered from the files in the Final_Project_Documents folder.
        - Must include description of the Petitioner and ultimate parent company business operations.
        - Must describe the job duties for the Beneficiary in the Qualifying Foreign Position in the relevant section.
        - Must describe any projects or budgets that the Beneficiary was responsible for in the Qualifying Foreign Position in the relevant section.
        - Must describe the job duties for the Beneficiary in the Proposed U.S. Position in the relevant section.
        - Must describe any projects or budgets that the Beneficiary will be responsible for in the Proposed U.S. Position in the relevant section.
        - Must quote the relevant USCIS requirements for the visa category the Beneficiary qualifies for based on the information provided in the files and explain how the position meets the requirements.
        - Must describe the reporting structure for the Beneficiary in the Qualifying Foreign Position using the names of all subordinates and supervisors and the names of their positions. 
        - Must describe the reporting structure for the Beneficiary in the Proposed U.S. Position using the names of all subordinates and supervisors and the names of their positions. 
        - Must list each file utilized in making a determination for content as numbered exhibits in the order the contents were used in the letter.
        - Must include the filing address for the L-1 petition based on the location of the U.S. Petitioner office location in the field indicated in the template.
        - Never overwrite the contents of the original files in the Final_Project_Documents folder."     
     
     Must save the generated support letter as 'AI_L1_sl.txt' in the Final_Project_Outputs folder. 
     
     After creating the AI_L1_sl.txt file must compare AI_L1_sl.txt file in the Final_Project_Outputs folder to the Sample_L1_sl.txt file in the Final_Project_Comparison folder and generate a report based on the following parameters:
        - Must rate the content similarity of the AI_L1_sl.txt file and the Sample_L1_sl.txt file on a 0 to 100 scale, with 0 evaluated as having no similarity and 100 being an exact match.
        - Must provide a summary of the differences in the content, evaluating the amount of content from the files in the Final_Project_Documents folder utilized.
        - Do not overwrite the contents of the AI_L1_sl.txt file or the Sample_L1_sl.txt file."
     
     Must save the report as 'AI_sl_comparison.txt' in the Final_Project_Outputs folder.
     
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
