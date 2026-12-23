---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ObjectPreview.OnPreviewGUI.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ObjectPreview.OnPreviewGUI.html"
source_sha256: 2a0644bc4dedfe951fdca1c546c8aa6e7ec192488bce8e8d7273e8a102f29289
---

# [ObjectPreview](ObjectPreview.md).OnPreviewGUI

## Declaration

```csharp
public void OnPreviewGUI(Rect r,
GUIStyle background);
```

### Parameters

| Parameter | Description |
| --- | --- |
| r | Rectangle in which to draw the preview. |
| background | Background image. |

### Description

Implement to create your own custom preview for the preview area of the inspector, primary editor headers and the object selector.

If you implement [OnInteractivePreviewGUI](ObjectPreview.OnInteractivePreviewGUI.md) then this will only be called for non-interactive custom previews.
The overidden method should use the rectangle passed in and render a preview of the asset into it.
The default implementation is a no-op.  
  
Additional resources: OnInteractivePreviewGUI.
