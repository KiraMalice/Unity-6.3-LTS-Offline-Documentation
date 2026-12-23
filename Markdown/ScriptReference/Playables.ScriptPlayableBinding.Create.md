---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Playables.ScriptPlayableBinding.Create.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Playables.ScriptPlayableBinding.Create.html"
source_sha256: 8ca3698011df35183ead15c15eee3317ce7ccf36f44fe5765ecb0baff63fb617
---

# [ScriptPlayableBinding](Playables.ScriptPlayableBinding.md).Create

## Declaration

```csharp
public static Playables.PlayableBinding Create(string name,
Object key,
Type type);
```

### Parameters

| Parameter | Description |
| --- | --- |
| key | A reference to a UnityEngine.Object that acts as a key for this binding. |
| type | The type of object that will be bound to the [ScriptPlayableOutput](Playables.ScriptPlayableOutput.md). |
| name | The name of the ScriptPlayableOutput. |

### Returns

**PlayableBinding**
Returns a [PlayableBinding](Playables.PlayableBinding.md) that contains information that is used to create a [ScriptPlayableOutput](Playables.ScriptPlayableOutput.md).

### Description

Creates a [PlayableBinding](Playables.PlayableBinding.md) that contains information representing a [ScriptPlayableOutput](Playables.ScriptPlayableOutput.md).

```csharp
using System.Collections.Generic;
using UnityEngine;
using UnityEngine.Playables;

public class CustomPlayableAsset : PlayableAsset
{
    public override Playable CreatePlayable(PlayableGraph graph, GameObject owner)
    {
        return Playable.Create(graph);
    }

    public override IEnumerable<PlayableBinding> outputs
    {
        get { yield return ScriptPlayableBinding.Create("ScriptPlayableOutput", this, typeof(Renderer)); }
    }
}
```
