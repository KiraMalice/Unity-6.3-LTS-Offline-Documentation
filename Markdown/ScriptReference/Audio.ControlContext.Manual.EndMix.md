---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Audio.ControlContext.Manual.EndMix.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Audio.ControlContext.Manual.EndMix.html"
source_sha256: 1018277e60516646bbcbda24a654e6620b0a48cde5c89e617af2d3f51ccddad6
---

# [ControlContext.Manual](Audio.ControlContext.Manual.md).EndMix

## Declaration

```csharp
public void EndMix(ChannelBuffer result);
```

### Parameters

| Parameter | Description |
| --- | --- |
| result | A buffer with a size that matches the [AudioFormat](Audio.AudioFormat.md) of the [ControlContext](Audio.ControlContext.md), usually specified on creation through [ControlContext.CreateManualControlContext](Audio.ControlContext.CreateManualControlContext.md). |

### Description

End a previously begun mix, additionally rendering any [RootOutputInstance](Audio.RootOutputInstance.md)s into .
