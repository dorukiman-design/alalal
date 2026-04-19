# hocam token koyamıyorum çünkü kabul etmiyor

import discord
from discord.ext import commands
import requests
import numpy as np
import tensorflow as tf
from PIL import Image

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)

@bot.event
async def on_ready():
    print(f'We have logged in as {bot.user}')

@bot.command()
async def tell_a_joke(ctx):
    await ctx.send("Arcturus: do you know why i sign autographs? BECAUSE IM A STAR!!!!")

@bot.command()
async def hornsounds(ctx, count_heh = 5):
    await ctx.send("dont disturb me im sleeping")

@bot.command()
async def what_did_you_do_yesterday(ctx, count_heh = 5):
    await ctx.send("kctmcgclczr46fwqfggknkknvkfgl")
    

def get_class(model_path="Path to model", labels_path="Path to labels", image_path="Path to image"):
    import numpy as np
import tensorflow as tf
from PIL import Image

def get_class(model_path, labels_path, image_path):
    # 1. Load the pre-trained model
    model = tf.keras.models.load_model(model_path)
    
    # 2. Load the labels from the text file
    with open(labels_path, 'r') as f:
        labels = [line.strip() for line in f.readlines()]

    # 3. Load and preprocess the image
    # Note: Target size should match your model's input shape (e.g., 224x224)
    img = Image.open(image_path).resize((224, 224))
    img_array = np.array(img) / 255.0  # Normalize to [0, 1]
    img_array = np.expand_dims(img_array, axis=0)  # Add batch dimension

    # 4. Perform inference
    predictions = model.predict(img_array)
    score = tf.nn.softmax(predictions[0])
    
    # 5. Get the result
    class_index = np.argmax(score)
    result_label = labels[class_index]
    confidence = 100 * np.max(score)

    return f"Prediction: {result_label} ({confidence:.2f}%)"

def get_duck_image_url():
    url = 'https://random-d.uk/api/random'
    res = requests.get(url)
    data = res.json()
    return data['url']

@bot.command()
async def DUCKCALL(ctx):
    image_url = get_duck_image_url()
    await ctx.send(image_url)

@bot.command()
async def Whatdoyouknowaboutthesecretsofexistence(ctx, count_heh = 5):
    await ctx.send("011101100110100101110011011010010111010000100000011000010010000001101100011010010110001001110010011000010111001001111001")

bot.run("")
