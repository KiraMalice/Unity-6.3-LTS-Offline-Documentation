---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.TreeView_1.RefreshCustomRowHeights.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.TreeView_1.RefreshCustomRowHeights.html"
source_sha256: a7d8efeb227da914c2f7066f4978243f2cf4c3ba5f9382355fb06c178d4d7257
---

# [TreeView<T0>](IMGUI.Controls.TreeView_1.md).RefreshCustomRowHeights

## Declaration

```csharp
protected void RefreshCustomRowHeights();
```

### Description

Refreshes the cache of custom row rects based on the heights returned by [GetCustomRowHeight](IMGUI.Controls.TreeView_1.GetCustomRowHeight.md).

This method calls [GetCustomRowHeight](IMGUI.Controls.TreeView_1.GetCustomRowHeight.md) for each of the current rows and caches the results. It is called automatically by the TreeView after [BuildRows](IMGUI.Controls.TreeView_1.BuildRows.md) is called to ensure heights are in sync with the rows. Calling this method manually is needed when row heights changes dynamically e.g after a user action changes the content of a row.
