---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MeshPreview.OnPreviewGUI.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MeshPreview.OnPreviewGUI.html"
source_sha256: e00863963e614a5b09ecd4ed29159ab7d647ce2d3761589a2806ba01dc82cac6
---

# [MeshPreview](MeshPreview.md).OnPreviewGUI

## Declaration

```csharp
public void OnPreviewGUI(Rect rect,
GUIStyle background);
```

### Parameters

| Parameter | Description |
| --- | --- |
| rect | Rectangle in which to draw the preview. |
| background | The background style. |

### Description

Call this from an [Editor.OnPreviewGUI](Editor.OnPreviewGUI.md) or [ObjectPreview.OnPreviewGUI](ObjectPreview.OnPreviewGUI.md) to draw a mesh preview.
