---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.TreeView_1.OnGUI.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.TreeView_1.OnGUI.html"
source_sha256: 20771ff040f6ed712a0b814253d5b2821ce636843bfde581da7860450d9ed1a5
---

# [TreeView<T0>](IMGUI.Controls.TreeView_1.md).OnGUI

## Declaration

```csharp
public void OnGUI(Rect rect);
```

### Parameters

| Parameter | Description |
| --- | --- |
| rect | Rect where the TreeView is rendered. |

### Description

This is the main GUI method of the TreeView, where the TreeViewItems are processed and drawn.

Call this at the point at which the TreeView should be rendered in the given Rect. If the TreeView is constructed with a [MultiColumnHeader](IMGUI.Controls.MultiColumnHeader.md) the header is included in the rect provided.
