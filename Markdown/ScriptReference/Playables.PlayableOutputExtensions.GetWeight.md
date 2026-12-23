---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Playables.PlayableOutputExtensions.GetWeight.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Playables.PlayableOutputExtensions.GetWeight.html"
source_sha256: fa41fb04c6d18ae61376e8147591fded9e381af40088fe95ff63992084cc022f
---

# [PlayableOutputExtensions](Playables.PlayableOutputExtensions.md).GetWeight

## Declaration

```csharp
public static float GetWeight(U output);
```

### Parameters

| Parameter | Description |
| --- | --- |
| output | The [PlayableOutput](Playables.PlayableOutput.md) used by this operation. |

### Returns

**float**
The weight of the connection to the source playable.

### Description

Returns the weight of the connection from the [PlayableOutput](Playables.PlayableOutput.md) to the source playable.

The details are specific to the type of PlayableOutput. For Example, in AnimationPlayableOutput, the weight determines how multiple outputs targeting animator will blend together.
