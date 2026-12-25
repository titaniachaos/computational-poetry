# The Space Between Us

An interactive Python poem for two voices.

The poem explores the desire to understand and to be understood. Two independent voices share an encounter in which each seeks to understand the other's experience while remaining free to express their own.

![Architecture of The Space Between Us: two independent voices, separate memories, and a shared encounter.](architecture.svg)

[Read the Python](the_space_between_us.py)

From the repository root, run:

```sh
python3 the-space-between-us/the_space_between_us.py
```

Take turns at a shared terminal. Speak freely, or use these commands:

- `/heard` — acknowledge the other person's latest words.
- `/silence` — choose silence. An empty line leaves its meaning unknown.
- `/pause` — request a pause; both voices must choose `/resume` to continue.
- `/end` — leave the conversation.

The program distinguishes acknowledging words from understanding them. It makes room for dialogue without claiming to achieve mutual understanding on behalf of either voice.

*I want there to be room for you.*  
*I want there to be room for me.*  
*I want neither of us to disappear for there to be an us.*
