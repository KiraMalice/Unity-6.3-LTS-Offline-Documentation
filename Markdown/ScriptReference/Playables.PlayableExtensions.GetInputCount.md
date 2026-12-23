---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Playables.PlayableExtensions.GetInputCount.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Playables.PlayableExtensions.GetInputCount.html"
source_sha256: 12239312e5d0b8688386a0007804f1a6a5f35c04933b7b70c196af21f6ac813d
---

# [PlayableExtensions](Playables.PlayableExtensions.md).GetInputCount

## Declaration

```csharp
public static int GetInputCount(U playable);
```

### Parameters

| Parameter | Description |
| --- | --- |
| playable | The [Playable](Playables.Playable.md) used by this operation. |

### Returns

**int**
The count of inputs on the Playable.

### Description

Returns the number of inputs supported by the [Playable](Playables.Playable.md).

The input count includes slots that aren't connected to anything. This is equivalent to, but much faster than calling GetInputs().Length.

Use this templated extension method on any type that inherits from [IPlayable](Playables.IPlayable.md).
