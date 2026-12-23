---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Audio.AudioPlayableBinding.Create.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Audio.AudioPlayableBinding.Create.html"
source_sha256: 6dac3b9b32f38d8ce9aac2c2478f43a9a24160c0af7f8196fcdf555bae53b499
---

# [AudioPlayableBinding](Audio.AudioPlayableBinding.md).Create

## Declaration

```csharp
public static Playables.PlayableBinding Create(string name,
Object key);
```

### Parameters

| Parameter | Description |
| --- | --- |
| key | A reference to a UnityEngine.Object that acts as a key for this binding. |
| name | The name of the AudioPlayableOutput. |

### Returns

**PlayableBinding**
Returns a [PlayableBinding](Playables.PlayableBinding.md) that contains information that is used to create an [AudioPlayableOutput](Audio.AudioPlayableOutput.md).

### Description

Creates a [PlayableBinding](Playables.PlayableBinding.md) that contains information representing an [AudioPlayableOutput](Audio.AudioPlayableOutput.md).
