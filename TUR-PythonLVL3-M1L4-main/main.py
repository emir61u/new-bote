import discord
from discord.ext import commands
from config import token
from logic import Pokemon,Fighter,Wizard
import random

# Bot için yetkileri/intents ayarlama
intents = discord.Intents.all()  

# Tanımlanmış bir komut önekine ve etkinleştirilmiş amaçlara sahip bir bot oluşturma
bot = commands.Bot(command_prefix='!', intents=intents)

# Bot çalışmaya hazır olduğunda tetiklenen bir olay
@bot.event
async def on_ready():
    print(f'Giriş yapıldı:  {bot.user.name}')  # Botun adını konsola çıktı olarak verir


# '!go' komutu
@bot.command()
async def go(ctx):
    author = ctx.author.name  # Mesaj yazarının adını alma
    # Kullanıcının zaten bir Pokémon'u olup olmadığını kontrol edin. Eğer yoksa, o zaman...
    if author not in Pokemon.pokemons.keys():
        x = random.randint(1,2)
        if x == 1:
            pokemon = Fighter(author)
        else:
            pokemon=Wizard(author)
        await ctx.send(await pokemon.info())  # Pokémon hakkında bilgi gönderilmesi
        image_url = await pokemon.show_img()  # Pokémon resminin URL'sini alma
        if image_url:
            embed = discord.Embed()  # Gömülü mesajı oluşturma
            embed.set_image(url=image_url)  # Pokémon'un görüntüsünün ayarlanması
            await ctx.send(embed=embed)  # Görüntü içeren gömülü bir mesaj gönderme
        else:
            await ctx.send("Pokémonun görüntüsü yüklenemedi!")
    else:
        await ctx.send("Zaten kendi Pokémonunuzu oluşturdunuz!")  # Bir Pokémon'un daha önce oluşturulup oluşturulmadığını gösteren bir mesaj
# Botun çalıştırılması
@bot.command()
async def attack(ctx):
    target=ctx.message.mentions[0]
    if target.name in Pokemon.pokemons and ctx.author.name in Pokemon.pokemons:
        enemy= Pokemon.pokemons[target.name]
        attacker= Pokemon.pokemons[ctx.author.name]
        result = await attacker.attack_func(enemy)
        await ctx.send(result)
bot.run(token)
