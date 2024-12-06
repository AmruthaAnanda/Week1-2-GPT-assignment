import chainlit as cl
from src.llm import imageanlyzed_and_askquestion
import base64
with open("chainlit.md", "r") as file:
    chainlit_md_content = file.read()
@cl.on_chat_start
async def on_chat_start():
    cl.user_session.set("chat_history", [])
    await cl.Message(content=chainlit_md_content).send()

@cl.on_message
async def main(message: cl.Message):
    messages = cl.user_session.get("chat_history", [])
    
    # Check if the message contains an image
    if message.elements:
        images = [file for file in message.elements if "image" in file.mime]
        
        if images:
            image_url = images[0].path
            
            with open(image_url, "rb") as image_file:
                image_Data = image_file.read()
                base64_encoded_imageData = base64.b64encode(image_Data).decode('utf-8')
                
                base64_image_url = f"data:image/png;base64,{base64_encoded_imageData}"
            text = message.content if message.content else ""
            combined_message = imageanlyzed_and_askquestion(base64_image_url, text)
            await cl.Message(content=combined_message).send()
       
                
            # Read the first image
            # with open(images[0].path, "rb") as f:
           
            #     image_data = f.read()
                # Process the image and get a response
                # prompt = "Anylize this image and provide a description what may be the symptoms."
                # image_response = await process_image_with_openai(image_data)
                # messages.append({"role": "user", "content": prompt})
                
                # completion = ask_docquestion(messages)
            # messages.append({"role": "assistant", "content": analyzed_image})
            # await cl.Message(content=analyzed_image).send()

    else:
           combined_message = imageanlyzed_and_askquestion("", message.content)
           await cl.Message(content=combined_message).send()
    messages.append(message.content)
    cl.user_session.set("chat_history", messages)
    # Handle text messages
    # messages.append({"role": "user", "content": message.content})
    # completion = ask_docquestion(messages)
    # messages.append({"role": "assistant", "content": completion})
    
    # Send a response back to the user
    # await cl.Message(content=completion).send()



   

