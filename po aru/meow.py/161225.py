# def find_pair(3,4,-1,10,12,2):
#     num = [3,4,-1,10,12]
#     seen = {}
#     for i, num in enumerate(num):
#         complement = 2 - num
#         if complement in seen:
#             return [complement,num]
#         seen[num] = i
#     return []


# num = 130
# rev = 0

# while num > 0:
#     d = num % 10
#     rev = rev * 10 + d
#     num = num // 10

# print(rev, "\n")

# year = 2009

# if not year % 4 and year % 100:
#     print("Year is leap")
# elif not year % 400:
#     print("Year is leap")    
# else:
#     print("Year is not leap")    


# a = 2 ** 10000
# print(len(str(a)))    



# def sum_positive_numbers(numbers):
#     total = 0
    
#     for num in numbers:

#         if num > 0:
#             total += num
            
#     return total


# print(sum_positive_numbers([1, -2, 3, 0]))  
# print(sum_positive_numbers([-1, -2, -3]))    



# def reverse_each_word(text):
   
#     words = text.split(" ")
    

#     reversed_words = [word[::-1] for word in words]
    
 
#     return " ".join(reversed_words)


# print(reverse_each_word("hello world"))         
# print(reverse_each_word("Python programming"))


# def count_even_odd(numbers):
   
#     even_count = 0
#     odd_count = 0
    

#     for num in numbers:
       
#         if num % 2 == 0:
#             even_count += 1
        
#         else:
#             odd_count += 1
            
    
#     print(even_count, odd_count)

# count_even_odd([1,2,3,4,5,6,7])



# def remove_consecutive_duplicates(numbers):
   
#     if not numbers:
#         return []

    
#     result = [numbers[0]]

 
#     for i in range(1, len(numbers)):
        
#         if numbers[i] != numbers[i-1]:
#             result.append(numbers[i])
            
#     return result


# print(remove_consecutive_duplicates([1, 1, 2, 2, 3,1]))    
# print(remove_consecutive_duplicates([5, 5, -1, -1, 0])) 



# def find_palindromes(text):
#     words = text.split()
#     result = []
#     for word in words:
#         reversed_word = word[::-1]
#         if word == reversed_word:
#             result.append(word)
#     print("".join(result))        
# find_palindromes("level noon python")    



# def fibonacci(n):
#     a,b = 0,1
#     if n == 0:
#         return a
#     for i in range(2,n+1):
#         a,b = b, a + b
#     return b

# print(fibonacci(7))    




import random


class Chef:
    def __init__(self, name, skill, speed, creativity):
        self.name = name
        self.skill = skill
        self.speed = speed
        self.creativity = creativity
        self.score = 0
        self.active = True

    def compete(self, opponent):
        points = self.skill + self.creativity - opponent.speed
        if points < 1:
            points = 1

        print(self.name, "earns", points, "points")
        self.score += points
        opponent.take_points(points)

    def take_points(self, points):
        self.score -= points
        if self.score < 0:
            self.score = 0
            self.active = False
            print(self.name, "has been eliminated! @_@")

    def is_active(self):
        return self.active

    def show_stats(self):
        print("Name:", self.name)
        print("Skill:", self.skill)
        print("Speed:", self.speed)
        print("Creativity:", self.creativity)
        print("Score:", self.score)
        print("Active:", self.active)
        



class CookingContest:
    def __init__(self):
        self.chefs = []

    def add_chef(self, chef):
        self.chefs.append(chef)

    def get_active_chefs(self):
        active_chefs = []
        for chef in self.chefs:
            if chef.is_active():
                active_chefs.append(chef)
        return active_chefs

    def start_contest(self):
        print("Contest started! =^-^=")

        while len(self.get_active_chefs()) > 1:
            active = self.get_active_chefs()

            chef1 = random.choice(active)
            chef2 = random.choice(active)

            while chef1 == chef2:
                chef2 = random.choice(active)

            print("Chef", chef1.name, "competes with", chef2.name)
            chef1.compete(chef2)

            if chef2.is_active():
                print("Chef", chef2.name, "competes with", chef1.name)
                chef2.compete(chef1)

            print("\nCurrent stats:")
            for chef in self.chefs:
                chef.show_stats()

    def show_winner(self):
        for chef in self.chefs:
            if chef.is_active():
                print("Winner:", chef.name, "🎉😺")
                return



chef1 = Chef("Alice", 10,5, 7)
chef2 = Chef("Bob",9,9,8)
chef3 = Chef("Carol", 12,7,7)

contest = CookingContest()
contest.add_chef(chef1)
contest.add_chef(chef2)
contest.add_chef(chef3)

contest.start_contest()
contest.show_winner()
    




import random

class Fighter:
    def __init__(self, name, health, attack, defense):
        self.name = name
        self.health = health
        self.attack = attack
        self.defense = defense
        self.alive = True

    def attack_enemy(self, enemy):
        damage = self.attack - enemy.defense
        if damage < 1:
            damage = 1

        print(self.name, "attacks", enemy.name)
        enemy.take_damage(damage)

    def take_damage(self, damage):
        self.health -= damage
        print(self.name, "takes", damage, "damage. Health:", self.health)

        if self.health <= 0:
            self.health = 0
            self.alive = False
            print(self.name, "has died")

    def is_alive(self):
        return self.alive

    def show_stats(self):
        print("Name:", self.name)
        print("Health:", self.health)
        print("Attack:", self.attack)
        print("Defense:", self.defense)
        print("Alive:", self.alive)
        



class BattleArena:
    def __init__(self):
        self.fighters = []

    def add_fighter(self, fighter):
        self.fighters.append(fighter)

    def get_alive_fighters(self):
        alive_fighters = []
        for fighter in self.fighters:
            if fighter.is_alive():
                alive_fighters.append(fighter)
        return alive_fighters

    def start_battle(self):
        print("Battle started! =^-^=\n")

        while len(self.get_alive_fighters()) > 1:
            alive = self.get_alive_fighters()

            fighter1 = random.choice(alive)
            fighter2 = random.choice(alive)

            while fighter1 == fighter2:
                fighter2 = random.choice(alive)

            fighter1.attack_enemy(fighter2)

            if fighter2.is_alive():
                fighter2.attack_enemy(fighter1)

            print("\nCurrent stats:")
            for fighter in self.fighters:
                fighter.show_stats()

    def show_winner(self):
        for fighter in self.fighters:
            if fighter.is_alive():
                print("Winner:", fighter.name)
                return



fighter1 = Fighter("Knight", 50, 15, 5)
fighter2 = Fighter("Orc", 50, 12, 3)
fighter3 = Fighter("Mage", 40, 18, 2)

arena = BattleArena()
arena.add_fighter(fighter1)
arena.add_fighter(fighter2)
arena.add_fighter(fighter3)

arena.start_battle()
arena.show_winner()

