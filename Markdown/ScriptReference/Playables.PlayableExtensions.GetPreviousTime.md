---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Playables.PlayableExtensions.GetPreviousTime.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Playables.PlayableExtensions.GetPreviousTime.html"
source_sha256: 25962778664048ff8c82b44d57d75b1fa889bc2bcc953e5c25db6b0ef247b709
---

# [PlayableExtensions](Playables.PlayableExtensions.md).GetPreviousTime

## Declaration

```csharp
public static double GetPreviousTime(U playable);
```

### Parameters

| Parameter | Description |
| --- | --- |
| playable | The [Playable](Playables.Playable.md) used by this operation. |

### Returns

**double**
The previous time in seconds.

### Description

Returns the previous local time of the [Playable](Playables.Playable.md).

Use this templated extension method on any type that inherits from [IPlayable](Playables.IPlayable.md).
