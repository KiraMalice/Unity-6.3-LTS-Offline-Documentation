---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Playables.PlayableExtensions.SetLeadTime.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Playables.PlayableExtensions.SetLeadTime.html"
source_sha256: d69c1a0d36372b1f9650aa9395eb9b059277192a3e808127117e5ffc81d96b1d
---

# [PlayableExtensions](Playables.PlayableExtensions.md).SetLeadTime

## Declaration

```csharp
public static void SetLeadTime(U playable,
float value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| playable | The [Playable](Playables.Playable.md) used by this operation. |
| value | The new lead time in seconds. |

### Description

Sets the [Playable](Playables.Playable.md) lead time in seconds.

`PrepareData()` is called when the lead time is greater than the [Playable](Playables.Playable.md) delay.  
  
Additional resources: [GetLeadTime](Playables.PlayableExtensions.GetLeadTime.md), [SetDelay](Playables.PlayableExtensions.SetDelay.md).  
  
Use this templated extension method on any type that inherits from [IPlayable](Playables.IPlayable.md).
