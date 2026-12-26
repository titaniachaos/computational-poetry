import asyncio


async def wait_for_you(answer):
    print("I have so much I want to tell you.")
    print("I want to know how you are.")
    print("I want you to want to know how I am.\n")

    await answer


async def carry_on():
    thoughts = (
        "One moment I hope that you will come back.",
        "The next I fear that I have already lost you.",
        "I look for all the mistakes I might have made.",
        "I want to do everything right.",
        "But it is not possible.",
        "I want to be close to you.",
        "I want to take care of myself.",
        "I do not know how to do that right now.",
        "I am nearly always waiting.",
    )

    for thought in thoughts:
        print(thought)
        await asyncio.sleep(0)


async def main():
    answer = asyncio.get_running_loop().create_future()

    waiting = asyncio.create_task(wait_for_you(answer))
    await asyncio.sleep(0)

    await carry_on()

    if not waiting.done():
        print("\nI do not want to live on standby.")
        print("I do not know how not to wait.")


if __name__ == "__main__":
    asyncio.run(main())
