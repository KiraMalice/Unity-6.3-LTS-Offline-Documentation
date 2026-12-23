---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.MultiColumnHeaderState.Column-autoResize.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.MultiColumnHeaderState.Column-autoResize.html"
source_sha256: 71814a0df07367473e4edbde89d2254c28d5484579aad47242295079fe09fc43
---

# [MultiColumnHeaderState.Column](IMGUI.Controls.MultiColumnHeaderState.Column.md).autoResize

## Declaration

```csharp
public bool autoResize;
```

### Description

Option to allow the column to resize automatically when resizing the entire MultiColumnHeader.

The default value is true which means that the column will resize automatically if the rect of the MultiColumHeader is changed. If false then the column width will remain unchanged until the user changes it by dragging. It is a good idea to have at least one column that are auto resizable to adjust to the width of the MultiColumnHeader.
