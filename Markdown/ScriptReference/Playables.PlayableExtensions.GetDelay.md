---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Playables.PlayableExtensions.GetDelay.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Playables.PlayableExtensions.GetDelay.html"
source_sha256: 9ce51b63d3a0e544af93ab3bf94f9420212f933662ed1b5cf9c1cb8aade190ca
---

**Method group is Obsolete**

# [PlayableExtensions](Playables.PlayableExtensions.md).GetDelay

## Declaration

```csharp
Obsolete 


public static double GetDelay(U playable);
```

### Parameters

| Parameter | Description |
| --- | --- |
| playable | The [Playable](Playables.Playable.md) used by this operation. |

### Returns

**double**
The delay in seconds.

### Description

Returns the delay of the playable.

The delay is **not** multiplied by the speed of the playable because it happens before the playable starts.  
  
Use this templated extension method on any type that inherits from [IPlayable](Playables.IPlayable.md).
