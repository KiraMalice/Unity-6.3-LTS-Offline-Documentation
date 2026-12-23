---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.Playables.TexturePlayableBinding.Create.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.Playables.TexturePlayableBinding.Create.html"
source_sha256: 27857fb6991bd37105b0384a27043193150f63e2903c73b022c5638346541fa1
---

**Experimental**: this API is experimental and might be changed or removed in the future.

# [TexturePlayableBinding](Experimental.Playables.TexturePlayableBinding.md).Create

## Declaration

```csharp
public static Playables.PlayableBinding Create(string name,
Object key);
```

### Parameters

| Parameter | Description |
| --- | --- |
| key | A reference to a UnityEngine.Object that acts as a key for this binding. |
| name | The name of the TexturePlayableOutput. |

### Returns

**PlayableBinding**
Returns a [PlayableBinding](Playables.PlayableBinding.md) that contains information that is used to create a [TexturePlayableOutput](Experimental.Playables.TexturePlayableOutput.md).

### Description

Creates a [PlayableBinding](Playables.PlayableBinding.md) that contains information representing a [TexturePlayableOutput](Experimental.Playables.TexturePlayableOutput.md).
