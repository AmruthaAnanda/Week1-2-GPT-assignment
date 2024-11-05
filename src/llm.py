from openai import OpenAI
import openai
from src.prompt import system_instruction
client = OpenAI()

messages = [{"role":"system","content":system_instruction}]

def ask_docquestion(messages, model="gpt-4o", temperature=0):
    completion = client.chat.completions.create(
        model=model,
        messages=messages,
        temperature=temperature
    )
     
    return completion.choices[0].message.content

def analyze_image(base64_image_url, model="gpt-4o" , temperature=0):
     completion = client.chat.completions.create(
        model=model,
        messages=[{"role":"user","content":[{"type":"text", "text":"Anylze the image."}, 
                                      {
                                          "type": "image_url",
                                           "image_url":{
                                               "url": base64_image_url,
                                           }
                                      }]}],
        temperature=temperature
    )
     return completion.choices[0].message.content
 
 
def imageanlyzed_and_askquestion(base64_image_url, text, model="gpt-4o", temperature=0):
    print(f"base64_image_url: {base64_image_url}")
    if base64_image_url:
        image_analyzed = analyze_image(base64_image_url, model, temperature),
        # messages.append({"role":"assistant", "content": {"type": "text", "text": image_analyzed}})
        print(f"image_analyzed: {image_analyzed}")
    else: 
          image_analyzed = ""
          print(f"image_analyzed: {image_analyzed}")
    # messages.append({"role":"user", "content":text})
    if not isinstance(image_analyzed, str):
        image_analyzed = str(image_analyzed)
   
    messages.append({"role":"assistant", "content": image_analyzed})
    messages.append({"role":"user","content": f"The image text is: {image_analyzed} + The regular text is: {text} " })
    print(f"userquestion: {text}")
    doc_question_anwser = ask_docquestion(messages, model, temperature)
    print(f"anwserquestion: {doc_question_anwser}")
    
    
    combined_message = f"{doc_question_anwser}"
    return combined_message
 
 
 
# def analyze_image(image_url,model="gpt-4o", temperature=0 ):
#      completion = client.chat.completions.create(
#         model=model,
#         messages=messages,
#         temperature=temperature
#     )
    
# async def process_image_with_openai(image_data):
#     response = await openai.ChatCompletion.create(
#         images= [image_data],
#         model="image-alpha-001",
#     )
#     return response['data']
    
  
