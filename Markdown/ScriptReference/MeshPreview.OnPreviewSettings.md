---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MeshPreview.OnPreviewSettings.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MeshPreview.OnPreviewSettings.html"
source_sha256: ca299a8721303a72262d293c7cdd4191c27b3edb0b803e697e2db09a6077c1c7
---

# [MeshPreview](MeshPreview.md).OnPreviewSettings

## Declaration

```csharp
public void OnPreviewSettings();
```

### Description

Call this from [Editor.OnPreviewSettings](Editor.OnPreviewSettings.md) or [ObjectPreview.OnPreviewSettings](ObjectPreview.OnPreviewSettings.md) to draw additional settings related to the mesh preview.

This is optional. Using this feature will enable settings to display a wireframe overlay, different render modes, and UV layout displays.
