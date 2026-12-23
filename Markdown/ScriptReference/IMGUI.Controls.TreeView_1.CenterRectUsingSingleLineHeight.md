---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.TreeView_1.CenterRectUsingSingleLineHeight.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.TreeView_1.CenterRectUsingSingleLineHeight.html"
source_sha256: 5fb71fc06bf15c3e9b61cb057eff0f9adbeeb77da1bc3ac1448cd8fa17fb903c
---

# [TreeView<T0>](IMGUI.Controls.TreeView_1.md).CenterRectUsingSingleLineHeight

## Declaration

```csharp
protected void CenterRectUsingSingleLineHeight(ref Rect rect);
```

### Parameters

| Parameter | Description |
| --- | --- |
| rect | Rect to be modified and centered. |

### Description

Modifies the input rect so it is centered and have a height equal to [EditorGUIUtility.singleLineHeight](EditorGUIUtility-singleLineHeight.md).

This method can be used in [RowGUI](IMGUI.Controls.TreeView_1.RowGUI.md) for centering and adjusting the row rect using [EditorGUIUtility.singleLineHeight](EditorGUIUtility-singleLineHeight.md). In general it is a good idea to use a rect with [EditorGUIUtility.singleLineHeight](EditorGUIUtility-singleLineHeight.md) for labels and controls if working with row heights larger than the default row height.  
  
Additional resources: ::RowGUI.
