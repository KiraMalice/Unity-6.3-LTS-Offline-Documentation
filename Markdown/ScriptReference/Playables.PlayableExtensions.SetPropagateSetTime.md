---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Playables.PlayableExtensions.SetPropagateSetTime.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Playables.PlayableExtensions.SetPropagateSetTime.html"
source_sha256: 550cfed3cfe0f08c3b3f29df3602ebded9c44c144c17abc7fd73f9bdd24f47db
---

# [PlayableExtensions](Playables.PlayableExtensions.md).SetPropagateSetTime

## Declaration

```csharp
public static void SetPropagateSetTime(U playable,
bool value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| playable | The [Playable](Playables.Playable.md) used by this operation. |
| value | True to enable time propagation. |

### Description

Changes the time propagation behavior of this [Playable](Playables.Playable.md).

When enabled, the playable will propagate its local time to its inputs.

When disabled, the playable will not propagate its local time to its inputs.

By default, this is disabled. It can be used to automatically synchronize the local time between an input and an output.

Use this templated extension method on any type that inherits from [IPlayable](Playables.IPlayable.md).
