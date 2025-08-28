from agents import Runner, set_tracing_disabled, SQLiteSession #, enable_verbose_stdout_logging
from my_agents.my_agents import assistant
#import asyncio

#enable_verbose_stdout_logging()  
#To turn on detailed logs in the standard output (stdout, usually your terminal/console).

# Disable tracing for cleaner output
set_tracing_disabled(True)

session = SQLiteSession("user_1", "chat.db")

# Add new items to a session
#new_items = [
  #  {"role": "user", "content": "Hello"},
 #   {"role": "assistant", "content": "Hi there!"}
#]

#async def main():              
    #await session.add_items(new_items) # add only return none
    #user_data = await session.get_items()# get all item in session
   # last_item = await session.pop_item()
  #  print(f"User: {user_data}")
 #   #for user in user_data:
#        #print(f"{user['role']}: {user['content']}:")
#    print(f"Last item remove: {last_item}") # Remove and return the most recent item


#asyncio.run(main())


while True:

    prompt = input("Write prompt here:")

    if prompt == "exit":
        break

#     Run the agent synchronously
    result = Runner.run_sync(
        starting_agent=assistant,
        input=prompt,
        session=session
    )

     #Print the agent's final output
    print(f"Love: {result.final_output}")












#SESSSION MANAGEMENT:
#add_items() → writes to DB (returns nothing useful).

#get_items() → retrieves the list of stored messages.

#pop_item() → retrieves & deletes the most recent item.