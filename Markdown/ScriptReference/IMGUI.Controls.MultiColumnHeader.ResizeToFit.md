---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.MultiColumnHeader.ResizeToFit.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.MultiColumnHeader.ResizeToFit.html"
source_sha256: 777d1d1c82e581ce8475364bb024cd02062526753014be49ecec9f4693536235
---

# [MultiColumnHeader](IMGUI.Controls.MultiColumnHeader.md).ResizeToFit

## Declaration

```csharp
public void ResizeToFit();
```

### Description

Resizes the column widths of the columns that have auto-resize enabled to make all the columns fit to the width of the MultiColumnHeader render rect.

If no columns have [MultiColumnHeaderState.Column.autoResize](IMGUI.Controls.MultiColumnHeaderState.Column-autoResize.md) enabled then this method does nothing. This method is also called when selecting the 'Resize To Fit' context menu of the MultiColumnHeader.
