---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.TreeView.DragAndDropArgs-performDrop.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.TreeView.DragAndDropArgs-performDrop.html"
source_sha256: 60568321ec6b1f8802a5d6af5000b5e240264ab05c6c52a34ea0cb06c5516283
---

**Method group is Obsolete**

# [TreeView.DragAndDropArgs](IMGUI.Controls.TreeView.DragAndDropArgs.md).performDrop

## Declaration

```csharp
Obsolete 

public bool performDrop;
```

### Description

This value is false as long as the mouse button is down, when the mouse button is released it is true.

When this value is true the drop should be peformed. The data backend should be changed and the TreeView should be reloaded to reflect the new state.
