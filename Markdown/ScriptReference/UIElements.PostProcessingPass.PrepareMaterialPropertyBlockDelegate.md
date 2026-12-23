---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.PostProcessingPass.PrepareMaterialPropertyBlockDelegate.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.PostProcessingPass.PrepareMaterialPropertyBlockDelegate.html"
source_sha256: 1ce46c8df9da92df6b39f13dd407efcfe503c5d9c885ec563fb893833d8c629e
---

**Method group is Obsolete**

# [PostProcessingPass](UIElements.PostProcessingPass.md).PrepareMaterialPropertyBlockDelegate

## Declaration

```csharp
Obsolete 


public delegate void PrepareMaterialPropertyBlockDelegate(MaterialPropertyBlock mpb,
UIElements.FilterFunction func);
```

### Parameters

| Parameter | Description |
| --- | --- |
| mpb | The property block to fill from the callback. |
| func | The input filter function value. |

### Description

The optional callback to prepare the material property block for the effect.
