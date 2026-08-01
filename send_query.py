import os
import sys
import discord
from dotenv import load_dotenv

def get_query():
    # If the user passed a query via command line arguments, use that
    if len(sys.argv) > 1:
        return " ".join(sys.argv[1:])
    # Otherwise, return the default hardcoded query
    else:
        return "/gexz symbol:SPY chart_type:Strike-based"

def main():
    query = get_query()
    if not query.strip():
        print("No query provided. Exiting.")
        return

    # Load the token from the .env file we created earlier
    load_dotenv()
    TOKEN = os.getenv('DISCORD_TOKEN')
    if not TOKEN:
        print("Error: DISCORD_TOKEN not found in .env file.")
        return

    CHANNEL_ID = 1502816654583791666

    # Set up the Discord client
    intents = discord.Intents.default()
    client = discord.Client(intents=intents)

    @client.event
    async def on_ready():
        print(f'Logged in to Discord as {client.user}')
        channel = client.get_channel(CHANNEL_ID)
        
        if channel:
            print(f"Sending query to channel: #{channel.name}...")
            await channel.send(query)
            print(f"Success! Query sent: '{query}'")
        else:
            print(f"Error: Could not find channel {CHANNEL_ID}.")
            print("Make sure your bot has been invited to the server and has permissions to view that channel and send messages in it.")
        
        # We are done, close the connection so the script ends
        await client.close()

    # Start the bot
    print("Connecting to Discord...")
    client.run(TOKEN)

if __name__ == '__main__':
    main()
