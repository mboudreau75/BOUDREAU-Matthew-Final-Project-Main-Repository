Final Project README - BOUDREAU, Matthew (LAW-897)

Overview of the Project and Purpose of the Codes Created for this Project:

This program is broken into three separate codes:
agent_project_combined.py
agent_project_sl_generate.py
agent_project_compare_generate.py

Using the three codes listed above, the purposes of this project are:

1) To allow the AI agent to be capable of reviewing multiple documents, including questionnaires, job descriptions, regulations, and organization charts, and determining whether an applicant meets the qualifications for a specified U.S. visa type based on all inputs (for this project the focus was on the L-1 visa category).
   1.a.) This includes assessing whether an employee has the requisite education credentials to meet regulations, has been employed in a similar field or by an affiliated company abroad for a minimum set period of time, and that the job being offered meets requirements for the visa type, among other criteria.
2) After making this assessment on the applicable visa category, to utilize the documents and a template letter format provided to synthesize a basic petition support letter that makes a clear argument, based on an accurate interpretation of the regulations provided, explaining the grounds by which the applicant meets the qualification for the visa.
   2.a.) These support letters are a core aspect of immigration petitions and are meant to both outline arguments for how an applicant meets the legal standard of qualification for a visa category, as well as to be used as a guide for how to interpret evidence that is included in a visa petition package submitted to U.S. Citizenship and Immigration Services.
3) After drafting the support letter, to compare its contents to that of a sample support letter and generate a report rating both the AI and Sample support letters performance in comparison and recommending potential edits to be made to improve the quality of the letters.
   3.a.) This report is helpful for pointing out clear deficiencies in the drafted materials and areas where inputs from the documents may have been summarized or lacked key details that could/should be incorporated.

The primary purpose behind having the AI agent go through this process of drafting this letter and report is to allow a legal expert in the field to utilize the AI agent to do an initial pass through the documents/information provided and make a surface level assessment of eligibility and synthesize the information it utilized to make that assessment into a reasonable argument in the same format of a future support letter. The legal expert will still need to verify that the AI agent has properly assessed the data provided, but the AI agent will have done some of the initial leg work of processing the documents and pointed out any clear deficiencies or highlighted major points to be considered. The generation of the support letter will also help to speed up the drafting process of the support letter by inputting basic key data in the correct format, allowing the legal expert to adjust the base AI letter to improve quality, but reducing some of the busy work by pointing out correct regulations to be referenced, budgets/financial figures mentioned, bulleted job duties, reporting structures, etc. This AI agent does not replace the legal expert, but rather supports the legal expert by reducing the amount of time spent on less legal analysis oriented tasks (time potentially being paid for by the client at significant rates).

Instruction for Using the Code:

1) Enter the Final_Project_Outputs folder and delete the placeholder .txt file inside (code will not function properly if there is a file in this folder prior to running and the syncing does not allow for empty folders, leading it to be deleted)
2) Access the agent_project_combined.py.
3) Press the play button. Program may take a few minutes to fully execute and in this particular code it may appear as though it has frozen, as it is executing the other codes.
4) Verify there are two files in the Final_Project_Outputs folder:

- AI_L1_sl.txt
- AI_sl_comparison.txt

If you need to re-test the code, please make sure to delete any .txt files in the Final_Project_Outputs folder prior to re-running the code and refresh the explorer as best practices.

Process of Writing the Code and Issues Encountered:

1) Quality of the AI Generated Support Letter

When I began this coding process, I was focused on trying to ensure that the AI agent had enough information to make an accurate assessment of the visa category eligibility of the beneficiary and that the final product of the AI generated support letter was as extensive as possible and fully utilized the information contained in the prepared documents. To do this, I drafted a template L-1 support letter with insert prompts to allow the AI agent to easily add basic provided information into the correct areas of the support letter, job descriptions based on similar industry positions, created organization charts, made up projects and budgets that the beneficiary had/would be overseeing, created a questionnaire with basic information needed for filling out the support letter, and found the most relevant statutes and USCIS guidance needed to fully make a determination and craft a proper argument that would be useful to a legal expert. The amount of information provided was sufficient to give the AI agent plenty of content to work with, but I often ran into issues in the early stages of the AI agent broadly summarizing information to an unnecessary/useless extent, defeating the purpose of having the AI agent draft the base letter. To overcome this, I began writing a more extensive prompt, adding required elements that needed to be included in the support letter. The quality of the letters produced varies each run, and occasionally the AI agent ignores a clearly stated command or clearly provided information (financial, names of reports, etc...) in favor of a broader description. I attempted to write the prompts as a step by step process to force the AI to acknowledge the different parts of the prompt, but this seemed to simply confuse the AI agent and could cause the code to fail. While the current quality of the support letters being generated is still below what I would have liked to see the AI agent produce, they are still useful as a basis for drafting the support letter and provide useful references to the documents provided.

2) Issues with code not executing fully:

Throughout this process I have encountered issues with the AI agent executing the code partially and stopping (drafting the support letter, but not saving it as a .txt file or saving it but not executing the code to compare the support letters / saving report as a .txt file). Initially. I attempted to have the AI agent do all of the above processes in a single code using a long, combined prompt, but the rate that the code failed to execute properly was high, requiring repeated running. This rate increased drastically when I implemented the comparison element, and this element was the least likely to execute. Based on repeated runnings of the code, it appeared the AI agent was calling tools so many times that it confused itself and would believe it had fully executed, even when no .txt file was created. I was able to largely resolve this issue by dividing these processes into two different codes (agent_project_sl_generate.py / agent_project_compare_generate.py), which reduced the AI agents confusion and fairly consistently allowed the generation of the AI generated support letter and then allowed the generating of the report. I also altered the file_write_tool so that it understood that it was only meant to write the .txt files to the Final_Project_Outputs folder, which helped with the code properly executing the creating/saving outputs to the specified .txt file.

After dividing the code, I then decided to implement a third code with the job of simply running the other two codes, so that there would be one single interaction with code capable of creating the same result (agent_project_combined.py). I was able to implement a step-by-step prompt for the AI to follow, which significantly improved its responsiveness and success rate, unlike what happened with the support letter generation. 

Testing and Rate of Success

This code has been tested thoroughly throughout this process for the purpose of verifying support letter and report quality and ensuring consistent execution of the code. Just prior to final submission I ran the code 10 consecutive times to find the rate of successful full execution of the codes involved. The final rate of successful full execution of all three codes was 9/10 (the report was not turned into a .txt file on 1 occasion but was in the terminal output), with the support letter being generated 10/10 times. 
