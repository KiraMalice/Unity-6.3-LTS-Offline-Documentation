---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.SearchField.OnToolbarGUI.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.SearchField.OnToolbarGUI.html"
source_sha256: b3746882a33b4e4af3723f5e4717dbfee6e73a408859565357e7bc92784484f1
---

# [SearchField](IMGUI.Controls.SearchField.md).OnToolbarGUI

## Declaration

```csharp
public string OnToolbarGUI(string text,
params GUILayoutOption[] options);
```

### Parameters

| Parameter | Description |
| --- | --- |
| text | Text string to display in the search field. |
| options | An optional list of layout options that specify extra layout properties.   Additional resources: [GUILayout.Width](GUILayout.Width.md), [GUILayout.Height](GUILayout.Height.md), [GUILayout.MinWidth](GUILayout.MinWidth.md), [GUILayout.MaxWidth](GUILayout.MaxWidth.md), [GUILayout.MinHeight](GUILayout.MinHeight.md), [GUILayout.MaxHeight](GUILayout.MaxHeight.md), [GUILayout.ExpandWidth](GUILayout.ExpandWidth.md), [GUILayout.ExpandHeight](GUILayout.ExpandHeight.md). |

### Returns

**string**
The text entered in the search field. The original input string is returned instead if the search field text was not changed.

### Description

This function displays the search field with the toolbar UI style and uses the GUILayout class to automatically calculate the position and size of the Rect it is rendered to. Pass an optional list to specify extra layout properties.

---

## Declaration

```csharp
public string OnToolbarGUI(Rect rect,
string text);
```

### Parameters

| Parameter | Description |
| --- | --- |
| rect | Rectangle to use for the search field. |
| text | Text string to display in the search field. |

### Returns

**string**
The text entered in the search field. The original input string is returned instead if the search field text was not changed.

### Description

This function displays the search field with a toolbar style in the given Rect.
