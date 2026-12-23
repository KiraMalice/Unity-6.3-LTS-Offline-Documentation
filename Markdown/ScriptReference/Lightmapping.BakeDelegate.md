---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Lightmapping.BakeDelegate.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Lightmapping.BakeDelegate.html"
source_sha256: b735bd1f3e7b0b640b072d20874f3432fc94d04b1b9a85764f008265243b10f5
---

# [Lightmapping](Lightmapping.md).BakeDelegate

## Declaration

```csharp
public delegate void BakeDelegate(ref float progress,
out bool done,
LightTransport.InputExtraction.BakeInput bakeInput);
```

### Parameters

| Parameter | Description |
| --- | --- |
| progress | The progress of the additional baking stage (0.0-1.0). This progress will be displayed in the progress bar. |
| done | Wether the additional bake is done. Set this to true to unlock the baking pipeline. |
| bakeInput | The [BakeInput](LightTransport.InputExtraction.BakeInput.md) extracted from the set of open scenes with [InputExtraction.ExtractFromScene](LightTransport.InputExtraction.ExtractFromScene.md). |

### Description

Delegate called at the last stage of the baking pipeline.
