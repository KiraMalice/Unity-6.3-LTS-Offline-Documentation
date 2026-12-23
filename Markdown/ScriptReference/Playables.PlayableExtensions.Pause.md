---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Playables.PlayableExtensions.Pause.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Playables.PlayableExtensions.Pause.html"
source_sha256: c53468c7689978d746431cbc3b2b93064af225abbd95916500f4d140d75f28db
---

# [PlayableExtensions](Playables.PlayableExtensions.md).Pause

## Declaration

```csharp
public static void Pause(U playable);
```

### Parameters

| Parameter | Description |
| --- | --- |
| playable | The [Playable](Playables.Playable.md) used by this operation. |

### Description

Tells to pause the [Playable](Playables.Playable.md).

When paused, the local time of this [Playable](Playables.Playable.md) will not be updated during the evaluation of the [PlayableGraph](Playables.PlayableGraph.md).
