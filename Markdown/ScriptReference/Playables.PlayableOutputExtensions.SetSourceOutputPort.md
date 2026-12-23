---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Playables.PlayableOutputExtensions.SetSourceOutputPort.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Playables.PlayableOutputExtensions.SetSourceOutputPort.html"
source_sha256: d36ddecdc2b74f0dec16e177e1014e5e1fcc9a5cba27f5b7fc07b31e3e369cbb
---

**Method group is Obsolete**

# [PlayableOutputExtensions](Playables.PlayableOutputExtensions.md).SetSourceOutputPort

## Declaration

```csharp
Obsolete 


public static void SetSourceOutputPort(U output,
int value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| output | The [PlayableOutput](Playables.PlayableOutput.md) used by this operation. |
| value | The new output port value. |

### Description

Sets the source playable's output connection index. For playables with multiple outputs, this determines which sub-branch of the source playable generates this output.
