---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Lightmapping.InputExtractionFunction.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Lightmapping.InputExtractionFunction.html"
source_sha256: f438013d1565c9aef4b01b5fdec90183ce19f090f611a7488c18357ab26bde86
---

# [Lightmapping](Lightmapping.md).InputExtractionFunction

## Declaration

```csharp
public delegate void InputExtractionFunction(LightTransport.InputExtraction.BakeInput bakeInput);
```

### Parameters

| Parameter | Description |
| --- | --- |
| bakeInput | The [BakeInput](LightTransport.InputExtraction.BakeInput.md) extracted from the set of open scenes with [InputExtraction.ExtractFromScene](LightTransport.InputExtraction.ExtractFromScene.md). |

### Description

Delegate used by Lightmapping.InputExtraction callback. This can be used to modify the [BakeInput](LightTransport.InputExtraction.BakeInput.md) in order to customize baking.
