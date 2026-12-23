---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.MultiColumnHeaderState.Column-allowToggleVisibility.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.MultiColumnHeaderState.Column-allowToggleVisibility.html"
source_sha256: bff20bf5221c0926f3130d67b9703591e242af35df0dcc7ef51928de24bcfff4
---

# [MultiColumnHeaderState.Column](IMGUI.Controls.MultiColumnHeaderState.Column.md).allowToggleVisibility

## Declaration

```csharp
public bool allowToggleVisibility;
```

### Description

Option to allow/disallow hiding the column from the context menu.

This state is used by the context menu of the MultiColumnHeader to enable/disable the column names in the menu. Ensure at least one column does not allow to toggle visibility so not all the columns can be hidden. When used with a TreeView it would be a good idea to disallow hiding the column with the TreeView foldout arrows.
