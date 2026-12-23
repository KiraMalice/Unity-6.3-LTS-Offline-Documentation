---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Audio.AudioPlayableOutput.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Audio.AudioPlayableOutput.html"
source_sha256: a7031bf91631206501273ef0a582e13f3c5e40008a400f8e47983e043e5fbcae
---

# AudioPlayableOutput

struct in
UnityEngine.Audio

/

Implemented in:[UnityEngine.AudioModule](UnityEngine.AudioModule.md)

  

Implements interfaces:[IPlayableOutput](Playables.IPlayableOutput.md)

## Declaration

```csharp

```

### Description

A [IPlayableOutput](Playables.IPlayableOutput.md) implementation that will be used to play audio.

NOTE: You can use [PlayableOutputExtensions](Playables.PlayableOutputExtensions.md) methods with AudioPlayableOutput objects.

### Static Properties

| Property | Description |
| --- | --- |
| [Null](Audio.AudioPlayableOutput.Null.md) | Returns an invalid AudioPlayableOutput. |

### Public Methods

| Method | Description |
| --- | --- |
| [GetEvaluateOnSeek](Audio.AudioPlayableOutput.GetEvaluateOnSeek.md) | Gets the state of output playback when seeking. |
| [SetEvaluateOnSeek](Audio.AudioPlayableOutput.SetEvaluateOnSeek.md) | Controls whether the output should play when seeking. |

### Static Methods

| Method | Description |
| --- | --- |
| [Create](Audio.AudioPlayableOutput.Create.md) | Creates an AudioPlayableOutput in the PlayableGraph. |
