import aiohttp  # Eşzamansız HTTP istekleri için bir kütüphane
import random
import asyncio
from datetime import datetime, timedelta
class Pokemon:
    pokemons = {}
    # Nesne başlatma (kurucu)
    def __init__(self, pokemon_trainer):
        self.pokemon_trainer = pokemon_trainer
        self.pokemon_number = random.randint(1, 1000)
        self.name = None
        if pokemon_trainer not in Pokemon.pokemons:
            Pokemon.pokemons[pokemon_trainer] = self
        else:
            self = Pokemon.pokemons[pokemon_trainer]

    async def get_name(self):
        # PokeAPI aracılığıyla bir pokémonun adını almak için asenktron metot
        url = f'https://pokeapi.co/api/v2/pokemon/{self.pokemon_number}'  # İstek için URL API
        async with aiohttp.ClientSession() as session:  #  HTTP oturumu açma
            async with session.get(url) as response:  # GET isteği gönderme
                if response.status == 200:
                    data = await response.json()  # JSON yanıtının alınması ve çözümlenmesi
                    return data['forms'][0]['name']  #  Pokémon adını döndürme
                else:
                    return "Pikachu"  # İstek başarısız olursa varsayılan adı döndürür
    async def get_hp(self):
        # PokeAPI aracılığıyla bir pokémonun adını almak için asenktron metot
        url = f'https://pokeapi.co/api/v2/pokemon/{self.pokemon_number}'  # İstek için URL API
        async with aiohttp.ClientSession() as session:  #  HTTP oturumu açma
            async with session.get(url) as response:  # GET isteği gönderme
                if response.status == 200:
                    data = await response.json()  # JSON yanıtının alınması ve çözümlenmesi
                    return data['stats'][0]['base_stat']  #  Pokémon adını döndürme
                else:
                    return "Pikachu"  # İstek başarısız olursa varsayılan adı döndürür
    async def get_attack(self):
        # PokeAPI aracılığıyla bir pokémonun adını almak için asenktron metot
        url = f'https://pokeapi.co/api/v2/pokemon/{self.pokemon_number}'  # İstek için URL API
        async with aiohttp.ClientSession() as session:  #  HTTP oturumu açma
            async with session.get(url) as response:  # GET isteği gönderme
                if response.status == 200:
                    data = await response.json()  # JSON yanıtının alınması ve çözümlenmesi
                    return data['stats'][1]['base_stat']  #  Pokémon adını döndürme
                else:
                    return "Pikachu"  # İstek başarısız olursa varsayılan adı döndürür
    async def get_defense(self):
        # PokeAPI aracılığıyla bir pokémonun adını almak için asenktron metot
        url = f'https://pokeapi.co/api/v2/pokemon/{self.pokemon_number}'  # İstek için URL API
        async with aiohttp.ClientSession() as session:  #  HTTP oturumu açma
            async with session.get(url) as response:  # GET isteği gönderme
                if response.status == 200:
                    data = await response.json()  # JSON yanıtının alınması ve çözümlenmesi
                    return data['stats'][2]['base_stat']  #  Pokémon adını döndürme
                else:
                    return "Pikachu"  # İstek başarısız olursa varsayılan adı döndürür

    async def attack_func(self, enemy):
        if isinstance(enemy,Wizard):
            shield = random.randint(1,5)
            if shield == 1:
                return f"{enemy.name} kalkan kullandı."
        damage = round(self.attack *(1- enemy.defense/(enemy.defense + 100)),2)
        if enemy.hp >damage:
            enemy.hp -=damage
            return f"{self.name} {enemy.name}'e {damage} hasar verdi.{enemy.name} in kalan canı:{enemy.hp}"
        else:
            enemy.hp=0
            return f"{self.name} {enemy.name}'e {damage} hasar verdi.{enemy.name} yenildi:("
        
        


    async def info(self):
        # Pokémon hakkında bilgi döndüren bir metot
        if not self.name:
            self.name = await self.get_name()# Henüz yüklenmemişse bir adın geri alınması
            self.hp = await self.get_hp()
            self.attack = await self.get_attack()
            self.defense = await self.get_defense()
            self.last_feed_time = datetime.now()
            self.img = await self.show_img()
        return f"Pokémonunuzun ismi: {self.name}\nPokémonunuzun canı: {self.hp}\nPokémonunuzun hasarı: {self.attack}\nPokémonunuzun defence: {self.defense}" # Pokémon adını içeren dizeyi döndürür

    async def show_img(self):
        # PokeAPI aracılığıyla bir pokémon görüntüsünün URL'sini almak için asenktron metot
        url = f'https://pokeapi.co/api/v2/pokemon/{self.pokemon_number}'  # İstek için URL API
        async with aiohttp.ClientSession() as session:  #  HTTP oturumu açma
            async with session.get(url) as response:  # GET isteği gönderme
                if response.status == 200:
                    data = await response.json()  # JSON yanıtının alınması ve çözümlenmesi
                    return data['sprites']['front_default']  #  Pokémon adını döndürme
                else:
                    return "Pikachu"
                
    async def feed(self, feed_interval=20, hp_increase=10):
        current_time = datetime.now()
        
        delta_time = timedelta(seconds=feed_interval)
        if (current_time - self.last_feed_time) > delta_time:
            self.hp += hp_increase
            self.last_feed_time = current_time
            return f"Pokémon sağlığı geri yüklenir. Mevcut sağlık: {self.hp}"
        else:
            return f"Pokémonunuzu şu zaman besleyebilirsiniz: {current_time+delta_time}"
                
class Fighter(Pokemon):
    async def attack_func(self, enemy):
        bonus_guc = random.randint(5,15)
        self.attack+=bonus_guc
        sonuc = await super().attack_func(enemy)
        self.attack-=bonus_guc
        return sonuc + f'\n{self.name} {bonus_guc} bonus güç kullandı'
    
    async def feed(self, feed_interval=20, hp_increase=10):
        abc=random.randint(5,15)
        hp_increase += abc
        return await super().feed(feed_interval,hp_increase)
        
class Wizard(Pokemon):
    async def feed(self, feed_interval=20, hp_increase=10):
        abc=random.randint(5,15)
        feed_interval -= abc
        return await super().feed(feed_interval,hp_increase)
if __name__ == "__main__":
    async def deneme():
        pokemon_1 = Fighter("Ash")
        pokemon_2 = Wizard("MMM")

        print(await pokemon_1.info())
        print(await pokemon_2.info())
        print("------------------")
        print(await pokemon_1.attack_func(pokemon_2))
        print(await pokemon_2.attack_func(pokemon_1))
        await asyncio.sleep(21)
        print(await pokemon_1.feed())
        print(await pokemon_2.feed())
    asyncio.run(deneme())



