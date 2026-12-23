---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RenderPipelineGraphicsSettingsEditorUtility.Rebind.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RenderPipelineGraphicsSettingsEditorUtility.Rebind.html"
source_sha256: 6d55cb11dcfe6c8dad24b0a4e573c3b0064365f8348d7a3af15bb97f166819c0
---

# [RenderPipelineGraphicsSettingsEditorUtility](Rendering.RenderPipelineGraphicsSettingsEditorUtility.md).Rebind

## Declaration

```csharp
public static void Rebind(Rendering.IRenderPipelineGraphicsSettings settings,
Type renderPipelineType);
```

### Parameters

| Parameter | Description |
| --- | --- |
| settings | A [IRenderPipelineGraphicsSettings](Rendering.IRenderPipelineGraphicsSettings.md) that should be the new value to bind. |
| settings | A Type that is used to specify which RenderPipeline we are updating. |

### Description

Update a IRenderPipelineGraphicsSettings. This will update the ProjectSettings > Graphics data if opened without reconstructing the window (rebinding the data).
