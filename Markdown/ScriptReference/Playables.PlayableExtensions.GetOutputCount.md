---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Playables.PlayableExtensions.GetOutputCount.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Playables.PlayableExtensions.GetOutputCount.html"
source_sha256: fbf5c7303d9542fdd350eb292762ddc282ae90648dde53646420681d672dee35
---

# [PlayableExtensions](Playables.PlayableExtensions.md).GetOutputCount

## Declaration

```csharp
public static int GetOutputCount(U playable);
```

### Parameters

| Parameter | Description |
| --- | --- |
| playable | The [Playable](Playables.Playable.md) used by this operation. |

### Returns

**int**
The count of outputs on the Playable.

### Description

Returns the number of outputs supported by the [Playable](Playables.Playable.md).

Currently only 1 output is supported.

Use this templated extension method on any type that inherits from [IPlayable](Playables.IPlayable.md).
