import requests
from bs4 import BeautifulSoup
from transformers import T5ForConditionalGeneration, T5Tokenizer

def get_website_information(url): #get text from the mukuru website
    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")
    '''extracts all visible text from the HTML parsed by BeautifulSoup, combines it into a single string (separated by spaces), and removes leading/trailing whitespace.
    This gives you the readable content of the web page, without HTML tags.'''
    return soup.get_text(separator = '',strip =True)



'''How it works:

Scrapes text from the Mukuru website
Uses T5 to generate questions from the text
Prints the generated questions'''

def question_generator(text,number_questions =5):
    text = get_website_information(url = "https://www.mukuru.com/")
    tokenizer = T5Tokenizer.from_pretrained("valhalla/t5-base-qg-hl")
    model = T5ForConditionalGeneration.from_pretrained("valhalla/t5-base-qg-hl")

    input_text = f"generate questions: {text}"
    input_ids = tokenizer.encode(input_text, return_tensors="pt", max_length=512, truncation=True)

    outputs = model.generate(
        input_ids=input_ids,
        max_length=64,
        num_return_sequences=number_questions,
        do_sample=True,
        top_k=50,
        top_p=0.95
    )
    
    questions = []
    for output in outputs:
        question = tokenizer.decode(output,skip_speacial_tokens = True)
        question.append(question)
    return questions 
if __name__ == "__main__":
    questions = question_generator()
    for i,q in enumerate(questions,1):
        print(f"Q{i}: {q}q")
    


#requires library to be installed by you pip install transformers torch requests beautifulsoup4