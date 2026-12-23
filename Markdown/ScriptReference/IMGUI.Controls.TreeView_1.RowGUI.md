---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.TreeView_1.RowGUI.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.TreeView_1.RowGUI.html"
source_sha256: 73298d05a765219c2facc903ee5cb8fba112f554efd2cd7690dabcf60225e756
---

# [TreeView<T0>](IMGUI.Controls.TreeView_1.md).RowGUI

## Declaration

```csharp
protected void RowGUI(RowGUIArgs<TIdentifier> args);
```

### Parameters

| Parameter | Description |
| --- | --- |
| args | Row data. |

### Description

Override this method to add custom GUI content for the rows in the TreeView.

This method is called once per visible row. The *See Also* section below links to methods and properties that can be used to tweak where the default icon, text and foldout arrow are rendered and other useful information when doing custom row content.  
  
If the TreeView is used in combination with a [MultiColumnHeader](IMGUI.Controls.MultiColumnHeader.md) then use the methods of RowGUIArgs to access information for the columns. See the manual for examples.  
  
Additional resources: [GetContentIndent](IMGUI.Controls.TreeView_1.GetContentIndent.md), [GetFoldoutIndent](IMGUI.Controls.TreeView_1.GetFoldoutIndent.md).
