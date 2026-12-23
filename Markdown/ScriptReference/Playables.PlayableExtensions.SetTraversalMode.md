---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Playables.PlayableExtensions.SetTraversalMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Playables.PlayableExtensions.SetTraversalMode.html"
source_sha256: e7063fe5f785c60913e41216887fe4b19c13c197606869d92b2732323172d95d
---

# [PlayableExtensions](Playables.PlayableExtensions.md).SetTraversalMode

## Declaration

```csharp
public static void SetTraversalMode(U playable,
Playables.PlayableTraversalMode mode);
```

### Parameters

| Parameter | Description |
| --- | --- |
| playable | The [Playable](Playables.Playable.md) used by this operation. |
| mode | The new traversal mode. |

### Description

Sets the propagation mode of PrepareFrame and ProcessFrame for the multi-output playable.
