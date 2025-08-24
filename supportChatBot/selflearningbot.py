import random # allows to import random numbers or characters
import re # helps you find patterns, replica, or match. Acts as an magnifying glass

class SelfLearningBot:
    negative_ref = ["no", "not", "never", "none", "nothing", "nowhere"] # our negative rsponses
    exit_cmnds = ["exit", "quit", "bye", "goodbye", "see you later"] # our exit commands

    def __init__(self): # constructor method, initializes the bot
        self.support_responses = {
            'ask_about_product': r'.*\s*product.*',
            'technical_support': r'.*\s*technical.*support.*',
            'about_returns': r'.\s*returnpolicy.*',
            'product_review': r'.\s*productreview.*',
            'general_query': r'.*how.*why.*what.*',
        }

    def greet(self): #greet fnction used to greet the user i.e. (self)#
        self.name = input("Hello! Welcome to our customer support chat. May I know your name? ") #self name is used to show that message om screen and waits for the user to type their name which will be saved in 'self.name'3
        will_help = input(f"Hi {self.name}, how can I assist you today? \n") #greets the user using their name, (that's an F-string) also saves the reply text in will_help#
        if will_help in self.negative_ref: #checks whether the users reply matches with the negative predefined words.#
            print("Alright, if you need any assistance in the future, feel free to reach out. Have a great day!")
            return
        self.chat() #if user didn't say negative word, the bot proceeds to the main chat flow.#

    def make_exit(self,reply): #takes user text reply as input#
        for command in self.exit_cmnds: #loops over each word in the list self.exit_cmnds#
            if command in reply: #checks whether the exit word exists anywhere inside user's reply/message#
                print("Thank you for chatting with us. Have a great day!")
                return True #stops the method and returns true to tell the caller. "yes, the user wants to exit."#
        return False #if the loop finishes without finding any exit word, it returns "fale".#
    
    def chat(self):
        reply = input ("Please tell me your query: ").lower() #takes user input and converts it to lowercase for easier matching#
        while not self.make_exit(reply): #thius line means to continue the code until user does not ask to exit or until user does not say the exit word.#
            reply = input(self.match_reply(reply)) #this line replies appropriate reply according to the user's message.#

    def match_reply(self, reply): #looks at what the user typed and decides what response to give back.
        for intent , regex_pattern in self.support_responses.items(): #loops through all the intent-patterns stored in self.support_responses.#
            found_match = re.search(regex_pattern, reply) #uses regex pattern to check if the user's message matches the platform.#
            if found_match and intent == 'ask_about_product':
                return self.ask_about_product()
            elif found_match and intent == 'technical_support':
                return self.technical_support()
            elif found_match and intent == 'about_returns':
                return self.about_returns()
            elif found_match and intent == 'product_review':
                return self.product_review()
            elif found_match and intent == 'general_query':
                return self.general_query()
        return self.no_match() #if none of the regexes matched the user's input, the bot calls a fallback method.

    def no_match(self): #gives below message when the bot doesnot understands user's reply.#
        return "I'm sorry, I didn't quite understand that. Could you please rephrase?"

    def ask_about_product(self): 
        responses = [
            "Sure! Could you please specify which product you're interested in?",
            "We have a wide range of products. Is there a specific category or item you're looking for?"
        ]
        return random.choice(responses)

    def technical_support(self):
        responses = [
            "I'm here to help with technical issues. Could you please describe the problem you're facing?",
            "For technical support, please provide more details about the issue so I can assist you better."
        ]
        return random.choice(responses)

    def about_returns(self):
        responses = [
            "Our return policy allows returns within 30 days of purchase. Would you like more details?",
            "You can return most items within 30 days. Are you looking for information on a specific product's return policy?"
        ]
        return random.choice(responses)

    def product_review(self):
        responses = [
            "We have reviews for most of our products. Is there a specific product you'd like to know more about?",
            "Customer reviews can be very helpful. Which product are you interested in?"
        ]
        return random.choice(responses)

    def general_query(self):
        responses = [
            "I'm here to help with any questions you have. Could you please provide more details?",
            "Feel free to ask any questions, and I'll do my best to assist you."
        ]
        return random.choice(responses)

    def no_match_intent(self):
        responses = [
            "I'm sorry, I didn't quite understand that. Could you please rephrase your question?",
            "Could you please provide more details or clarify your query?"
        ]
        return random.choice(responses) 

#run the bot
bot = SelfLearningBot()
bot.greet()