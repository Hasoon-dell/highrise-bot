from highrise import BaseBot, Position, User, TipUserRequest
import random
import asyncio

class MyBot(BaseBot):
    async def on_start(self, session):
        print("✅ Bot started and connected to Highrise!")

        # Move bot to a fixed position (away from the door)
        await self.highrise.teleport(
            session.user_id,
            Position(x=3.0, y=0.0, z=3.0, facing="Front")
        )
        await self.highrise.chat("🤖 Hello! I'm alive and ready!")

    async def on_chat(self, user: User, message: str):
        msg = message.lower().strip()

        # Greeting
        if msg == "hi":
            await self.highrise.chat(f"👋 Hey {user.username}!")

        # Help menu
        elif msg == "!help":
            await self.highrise.chat(
                "📜 Commands: hi, !dance, !wave, !sit, !joke, !spam <msg>, !move, !randomtp, !tip <user> <amount>"
            )

        # Dance
        elif msg == "!dance":
            await self.highrise.chat("💃 Dancing time!")
            await self.highrise.send_emote(user.id, "dance-macarena")

        # Wave
        elif msg == "!wave":
            await self.highrise.send_emote(user.id, "wave")

        # Sit
        elif msg == "!sit":
            await self.highrise.send_emote(user.id, "sit")

        # Tell a joke
        elif msg == "!joke":
            jokes = [
                "😂 Why don’t skeletons fight each other? They don’t have the guts.",
                "🤣 I told my computer I needed a break, and it froze.",
                "😆 Why was the math book sad? Because it had too many problems."
            ]
            await self.highrise.chat(random.choice(jokes))

        # Spam message (5 times)
        elif msg.startswith("!spam "):
            spam_text = message[6:]
            for _ in range(5):
                await self.highrise.chat(spam_text)
                await asyncio.sleep(1)

        # Move bot to center
        elif msg == "!move":
            await self.highrise.teleport(
                self.session.user_id,
                Position(x=5.0, y=0.0, z=5.0, facing="Front")
            )
            await self.highrise.chat("🟢 Moved to the center!")

        # Random teleport
        elif msg == "!randomtp":
            x = random.uniform(-5.0, 5.0)
            z = random.uniform(-5.0, 5.0)
            await self.highrise.teleport(
                self.session.user_id,
                Position(x=x, y=0.0, z=z, facing=random.choice(["Front", "Back", "Left", "Right"]))
            )
            await self.highrise.chat(f"🎲 Random teleport to ({round(x,1)}, {round(z,1)})")

        # Tip a user
        elif msg.startswith("!tip "):
            try:
                parts = message.split()
                target_name = parts[1]
                amount = int(parts[2])

                users = await self.highrise.get_room_users()
                target = next((u for u, _ in users.content if u.username.lower() == target_name.lower()), None)

                if target:
                    await self.highrise.send_request(TipUserRequest(target.id, "gold_bar", amount))
                    await self.highrise.chat(f"💰 Tipped {amount} gold to {target.username}!")
                else:
                    await self.highrise.chat("⚠️ User not found in room.")
            except Exception as e:
                await self.highrise.chat("⚠️ Usage: !tip <username> <amount>")

    async def on_user_join(self, user: User):
        await self.highrise.chat(f"🎉 Welcome, {user.username}! Type !help to see commands.")
