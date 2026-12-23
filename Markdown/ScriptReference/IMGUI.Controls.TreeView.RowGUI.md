---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.TreeView.RowGUI.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.TreeView.RowGUI.html"
source_sha256: eb3095a3fbb8c91a403c9d5700c61f83dd3a6184842118dd44d6b1aeb54d86e8
---

**Method group is Obsolete**

# [TreeView](IMGUI.Controls.TreeView.md).RowGUI

## Declaration

```csharp
Obsolete 


protected void RowGUI(RowGUIArgs args);
```

### Parameters

| Parameter | Description |
| --- | --- |
| args | Row data. |

### Description

Override this method to add custom GUI content for the rows in the TreeView.

This method is called once per visible row. The *See Also* section below links to methods and properties that can be used to tweak where the default icon, text and foldout arrow are rendered and other useful information when doing custom row content.  
  
If the TreeView is used in combination with a [MultiColumnHeader](IMGUI.Controls.MultiColumnHeader.md) then use the methods of RowGUIArgs to access information for the columns. See the manual for examples.  
  
Additional resources: [GetContentIndent](UIElements.TreeView.GetContentIndent.md), [GetFoldoutIndent](UIElements.TreeView.GetFoldoutIndent.md).
