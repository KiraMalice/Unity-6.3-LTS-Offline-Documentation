---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SceneView.FrameSelected.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SceneView.FrameSelected.html"
source_sha256: 1c1084c8b4fc10275c063c2eeb60cee519e20fe29424389b8e4a28bf8afacdac
---

# [SceneView](SceneView.md).FrameSelected

## Declaration

```csharp
public bool FrameSelected();
```

## Declaration

```csharp
public bool FrameSelected(bool lockView);
```

### Parameters

| Parameter | Description |
| --- | --- |
| lockView | Whether the view should be locked to the selection. |

### Returns

**bool**
Returns true if the current selection fits in the Scene view. Returns false otherwise.

### Description

Frame the object selection in the Scene view.
