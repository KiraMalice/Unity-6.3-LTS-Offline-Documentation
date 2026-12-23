---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Playables.PlayableExtensions.GetLeadTime.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Playables.PlayableExtensions.GetLeadTime.html"
source_sha256: 8b450f479d67507e4f2320a2d11a748a0af955a9679996aa36aab84aaa99ef4b
---

# [PlayableExtensions](Playables.PlayableExtensions.md).GetLeadTime

## Declaration

```csharp
public static float GetLeadTime(U playable);
```

### Parameters

| Parameter | Description |
| --- | --- |
| playable | The [Playable](Playables.Playable.md) used by this operation. |

### Description

Returns the [Playable](Playables.Playable.md) lead time in seconds.

`PrepareData()` is called when the lead time is greater than the [Playable](Playables.Playable.md) delay.  
  
Additional resources: [SetLeadTime](Playables.PlayableExtensions.SetLeadTime.md), [SetDelay](Playables.PlayableExtensions.SetDelay.md).  
  
Use this templated extension method on any type that inherits from [IPlayable](Playables.IPlayable.md).
