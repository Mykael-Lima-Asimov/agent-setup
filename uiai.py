from agno.models.groq import Groq
from agno.models.message import Message
from dotenv import load_dotenv
from dotenv import find_dotenv

load_dotenv(find_dotenv())

model = Groq(id = 'llama-3.3-70b-versatile', temperature = 0.7)

user_message = Message(role="user", content="Olá, meu nome é Rodrigo")

assistant_msg = Message(role="assistant", content="")

response = model.invoke([ 
	user_message, 
	assistant_msg]) 
	        
print(response.content)