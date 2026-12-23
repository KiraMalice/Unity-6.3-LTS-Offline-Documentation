---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Playables.PlayableExtensions.SetDone.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Playables.PlayableExtensions.SetDone.html"
source_sha256: ecae9083b4c7bc887cc1f82970ebba2e4a6a0a3af37f3a1f7c87572052afbadb
---

# [PlayableExtensions](Playables.PlayableExtensions.md).SetDone

## Declaration

```csharp
public static void SetDone(U playable,
bool value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| playable | The [Playable](Playables.Playable.md) used by this operation. |
| value | True if the operation is completed, false otherwise. |

### Description

Changes a flag indicating that a playable has completed its operation.

Use this templated extension method on any type that inherits from [IPlayable](Playables.IPlayable.md).
