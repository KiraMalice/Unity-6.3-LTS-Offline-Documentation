---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RenderPipelineGlobalSettings.Initialize.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RenderPipelineGlobalSettings.Initialize.html"
source_sha256: 1c3785ae4b2c68e2efd58c474c4de9881792b524696d17957462b107d6a9af18
---

# [RenderPipelineGlobalSettings](Rendering.RenderPipelineGlobalSettings.md).Initialize

## Declaration

```csharp
public void Initialize(Rendering.RenderPipelineGlobalSettings source);
```

### Parameters

| Parameter | Description |
| --- | --- |
| source | [RenderPipelineGlobalSettings](Rendering.RenderPipelineGlobalSettings.md) that Unity will copy values from. Optional. |

### Description

Editor-only function that initializes the [RenderPipelineGlobalSettings](Rendering.RenderPipelineGlobalSettings.md).

If you provide another `RenderPipelineGlobalSettings` in `source`, Unity will use its values to initialize these `RenderPipelineGlobalSettings`.
