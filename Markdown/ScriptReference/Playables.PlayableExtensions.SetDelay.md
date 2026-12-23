---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Playables.PlayableExtensions.SetDelay.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Playables.PlayableExtensions.SetDelay.html"
source_sha256: b94ceac9f16f2cc832c376bcbebb1f029a92c3d856a9cf3b354bd77869fb27ca
---

**Method group is Obsolete**

# [PlayableExtensions](Playables.PlayableExtensions.md).SetDelay

## Declaration

```csharp
Obsolete 


public static void SetDelay(U playable,
double delay);
```

### Parameters

| Parameter | Description |
| --- | --- |
| playable | The [Playable](Playables.Playable.md) used by this operation. |
| delay | The delay in seconds. |

### Description

Set a delay until the playable starts.

The delay is **not** multiplied by the speed of the playable because it happens before the playable starts.  
  
Use this templated extension method on any type that inherits from [IPlayable](Playables.IPlayable.md).
