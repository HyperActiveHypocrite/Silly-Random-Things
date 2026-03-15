#####################################

# David Bot - 
# Created by Andrea - 
# fun fact did you know you have to pay for OPEN AI WHAT
# also for all you suckers reading this you do need to pip install discord

########### Imports #################

import discord
import requests
from discord.ext import commands
import json
import random
from parse import parse
import asyncio
import os


############# log into discord server with the bot ###############

class MyClient(discord.Client):

  async def send_announcement(self, message):
    channel = self.get_channel(1467684754898817145)

    if channel:
      await channel.send(message)

  async def on_ready(self):
    print(f"I love computer science, {self.user.name}")
    await self.send_announcement("Im online!")


########### Member Join Event ##############

  async def on_member_join(self, member):
    await member.send(f"Hi my name is David Bot, and welcome {member.name}")


######### General Commands #################

  async def on_message(self, message):

    if message.author == self.user:
      return


######## simple commands ########

    if message.content.startswith('$peachy'):
      await message.channel.send('Made David bot')

    if message.content.startswith('$meme'):
      await message.channel.send(get_meme())

    if message.content.startswith('$am'):
      await message.channel.send('hi sam')


######## quote command ########

    if message.content.startswith('$quote'):

      channel = self.get_channel(1228514528367476736)
      messages = []

      async for msg in channel.history(limit=1000):
        if msg.author.bot or not msg.content:
          continue

        if parse("{text} - {name}", msg.content):
          if msg.content.lower().endswith("- david"):
            messages.append(msg.content)

      if not messages:
        await message.channel.send("Nothing found.")
        return

      await message.channel.send(random.choice(messages))


######## 8ball ########

    if message.content.startswith('$8ball'):

      question = message.content.replace('$8ball ', '')
      answer = random.choice(responses)

      await message.channel.send(
        f"🎱 **Question:** {question}\n**Answer:** {answer}"
      )


######## word filters ########

    if "chatgpt" in message.content.lower():
      await message.delete()
      await message.channel.send(
        f"{message.author.mention} we don't talk about THAT here"
      )

    if "colin" in message.content.lower():
      await message.channel.send("We love Colin ❤️")


######## Reddit API ########

def get_meme():
  response = requests.get('https://meme-api.com/gimme')
  json_data = json.loads(response.text)
  return json_data['url']


################ Misc ################

responses = [
    "I think so",
    "Keep working hard!",
    "You will have a fever in 3 days",
    "Most likely.",
    "Let's look up the answers together",
    "Let me jot that down",
    "Yeaaaahh no",
    "Ask Sharon",
    "Yes!",
    "Uhhh ask me next class",
    "I think you forgot your lobotomy appointment",
    "That’s not what CS Jesus would do",
    "Sharon said yes",
    "Sharon said no",
    "I’m docking your clicker points",
    "What would Dr. Phil do in this situation?",
    "I am not teaching all of these CS classes for you to be asking me that",
    "That’s a weird sounding anime",
    ":david_chill_out:"
]


###################### Bot Setup ################################

intents = discord.Intents.default()
intents.message_content = True
intents.members = True

client = MyClient(intents=intents)
client.run('INSERT YOUR OWN TOKEN HERE!') #IM NOT GIVING YOU MY TOKEN THAT IS A SECRUITY ISSUE