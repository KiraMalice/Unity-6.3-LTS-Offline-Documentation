---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.PostProcessingPass.ApplyFilterPassSettingsDelegate.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.PostProcessingPass.ApplyFilterPassSettingsDelegate.html"
source_sha256: 99bcc18e34209531ed52ac29145c394bc07ca262c525ecd8cb5e65229fcf9d07
---

# [PostProcessingPass](UIElements.PostProcessingPass.md).ApplyFilterPassSettingsDelegate

## Declaration

```csharp
public delegate void ApplyFilterPassSettingsDelegate(MaterialPropertyBlock mpb,
UIElements.FilterPassContext context);
```

### Parameters

| Parameter | Description |
| --- | --- |
| mpb | The property block to fill from the callback. |
| context | The context of the filter pass for which the function is being called. |

### Description

The optional callback to prepare the material property block for the effect.
