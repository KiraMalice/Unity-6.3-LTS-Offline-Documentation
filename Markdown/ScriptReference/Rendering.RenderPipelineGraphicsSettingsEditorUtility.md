---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.RenderPipelineGraphicsSettingsEditorUtility.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.RenderPipelineGraphicsSettingsEditorUtility.html"
source_sha256: 4704d531d9dfb91e1b40a3e47972612a15d121f2cb22840c4a422cae9419eaec
---

# RenderPipelineGraphicsSettingsEditorUtility

class in
UnityEditor.Rendering

## Declaration

```csharp

```

### Description

Helper class that contains a utility function on [IRenderPipelineGraphicsSettings](Rendering.IRenderPipelineGraphicsSettings.md) for Editor.

### Static Methods

| Method | Description |
| --- | --- |
| [ForEachFieldOfType](Rendering.RenderPipelineGraphicsSettingsEditorUtility.ForEachFieldOfType.md) | Iterate on each fields of the IRenderPipelineGraphicsSettings of type T and perform the given callback on them. |
| [Rebind](Rendering.RenderPipelineGraphicsSettingsEditorUtility.Rebind.md) | Update a IRenderPipelineGraphicsSettings. This will update the ProjectSettings > Graphics data if opened without reconstructing the window (rebinding the data). |
| [RecreateRenderPipelineMatchingSettings](Rendering.RenderPipelineGraphicsSettingsEditorUtility.RecreateRenderPipelineMatchingSettings.md) | Force the current render pipeline to be reconstructed if the given settings is used by it. |
| [RemoveRenderPipelineGraphicsSettingsWithMissingScript](Rendering.RenderPipelineGraphicsSettingsEditorUtility.RemoveRenderPipelineGraphicsSettingsWithMissingScript.md) | Call this method to remove null settings from all RenderPipelineGlobalSettings that assigned in the GraphicsSettings. |
