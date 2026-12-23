---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ObjectPreview.OnInteractivePreviewGUI.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ObjectPreview.OnInteractivePreviewGUI.html"
source_sha256: 11cba0c221f5b482b4ed48dfda0f7f6e43aaec4210a7aff0c1148a9077dd6e67
---

# [ObjectPreview](ObjectPreview.md).OnInteractivePreviewGUI

## Declaration

```csharp
public void OnInteractivePreviewGUI(Rect r,
GUIStyle background);
```

### Parameters

| Parameter | Description |
| --- | --- |
| r | Rectangle in which to draw the preview. |
| background | Background image. |

### Description

Implement to create your own interactive custom preview. Interactive custom previews are used in the preview area of the inspector and the object selector.

Implement this instead of [OnPreviewGUI](ObjectPreview.OnPreviewGUI.md) if you only want to display interactive custom previews (you can implement both if some previews are interactive and others aren't).
The overidden method should use the rectangle passed in and render a preview of the asset into it.
The default implementation is a no-op.
