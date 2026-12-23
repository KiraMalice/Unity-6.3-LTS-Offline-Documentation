---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Playables.PlayableExtensions.IsDone.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Playables.PlayableExtensions.IsDone.html"
source_sha256: 02b6a5faf3d6071a68c1205f3fb51cf07a7a13b26e12997078090f39c59e5933
---

# [PlayableExtensions](Playables.PlayableExtensions.md).IsDone

## Declaration

```csharp
public static bool IsDone(U playable);
```

### Parameters

| Parameter | Description |
| --- | --- |
| playable | The [Playable](Playables.Playable.md) used by this operation. |

### Returns

**bool**
True if the playable has completed its operation, false otherwise.

### Description

Returns a flag indicating that a playable has completed its operation.

If the duration of the playable is set, when the time of the playable reaches its duration during playback this flag will be set to true.

Use this templated extension method on any type that inherits from [IPlayable](Playables.IPlayable.md).
