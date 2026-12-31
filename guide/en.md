# Explainer video

Create a narrated animation in the user's language. Use Core Dumped as a reference for the script and 3Blue1Brown for the visuals.

## Script

Before writing, consider what viewers already know and what you want them to understand by the end. Choose how to get them there. When you review the script, fill in any key steps viewers would otherwise have to guess.

### Optional techniques

Before choosing a technique, consider what specific difficulty it would address for viewers. Feel free to adapt these ideas, use others, or skip them all. If a direct explanation is clearer, use it.

| What viewers might find hard to understand | What might help |
| --- | --- |
| Why a solution is needed | Try the intuitive approach and see where it falls short. |
| Why an outcome is surprising | Trace the expected and actual outcomes back to the step where they diverge. |
| What caused a change | Repeat the same example with just one condition changed. |
| How several simultaneous actions relate to one another | Follow one element and show how each action affects it. |
| How something with many parts works | Give a familiar mechanism a name and use it as a single building block. |

## Production

Keep the configured voice and pace unless the user requests a change. The engine defaults to M3 at 0.9×.

`video topic.script topic.mp4` generates the video and subtitles. The executable is in the skill root (`video.exe` on Windows).

[Technical reference](reference-en.md) · [Examples](../examples/)
