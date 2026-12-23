---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Playables.PlayableExtensions.GetPropagateSetTime.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Playables.PlayableExtensions.GetPropagateSetTime.html"
source_sha256: 2f93ca612bcc68b4d384e1ddc910b72657c8e680adf555923cbc891a4a4e6d8f
---

# [PlayableExtensions](Playables.PlayableExtensions.md).GetPropagateSetTime

## Declaration

```csharp
public static bool GetPropagateSetTime(U playable);
```

### Parameters

| Parameter | Description |
| --- | --- |
| playable | The [Playable](Playables.Playable.md) used by this operation. |

### Returns

**bool**
True if time propagation is enabled.

### Description

Returns the time propagation behavior of this [Playable](Playables.Playable.md).

When enabled, the playable will propagate its local time to its inputs.

When disabled, the playable will not propagate its local time to its inputs.

By default, this is disabled. It can be used to automatically synchronize the local time between an input and an output.

Use this templated extension method on any type that inherits from [IPlayable](Playables.IPlayable.md).
