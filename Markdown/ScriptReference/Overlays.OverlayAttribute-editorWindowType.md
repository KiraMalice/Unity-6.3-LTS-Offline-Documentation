---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Overlays.OverlayAttribute-editorWindowType.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Overlays.OverlayAttribute-editorWindowType.html"
source_sha256: 54a0a5d38569660d3db8d85e1748f50cec6c9ba19e9ac8db826e37c8feb11bec
---

# [OverlayAttribute](Overlays.OverlayAttribute.md).editorWindowType

## Declaration

```csharp
public Type editorWindowType;
```

### Description

Defines which [EditorWindow](EditorWindow.md) type the overlay is used in.

To make an overlay available in all Editor windows, specify `EditorWindow` as the type. To make the overlay available in the Scene view only, set `SceneView` as the type. If you omit this property, then you must instantiate the overlay with [SceneView.AddOverlayToActiveView](SceneView.AddOverlayToActiveView.md) or [OverlayCanvas.Add](Overlays.OverlayCanvas.Add.md).
