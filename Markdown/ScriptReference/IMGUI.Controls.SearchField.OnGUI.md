---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.SearchField.OnGUI.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.SearchField.OnGUI.html"
source_sha256: 3507cc1cc754432c77bab5c696445786172a64be004554a6eaa24299fbd12691
---

# [SearchField](IMGUI.Controls.SearchField.md).OnGUI

## Declaration

```csharp
public string OnGUI(string text,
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

This function displays the search field with the default UI style and uses the GUILayout class to automatically calculate the position and size of the Rect it is rendered to. Pass an optional list to specify extra layout properties.

---

## Declaration

```csharp
public string OnGUI(Rect rect,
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

This function displays the search field with the default UI style in the given Rect.

---

## Declaration

```csharp
public string OnGUI(Rect rect,
string text,
GUIStyle style,
GUIStyle cancelButtonStyle,
GUIStyle emptyCancelButtonStyle);
```

### Parameters

| Parameter | Description |
| --- | --- |
| rect | Rectangle to use for the search field. |
| text | Text string to display in the search field. |
| style | The text field style. |
| cancelButtonStyle | The cancel button style used when there is text in the search field. |
| emptyCancelButtonStyle | The cancel button style used when there is no text in the search field. |

### Returns

**string**
The text entered in the SearchField. The original input string is returned instead if the search field text was not changed.

### Description

This function displays a search text field with the given Rect and UI style parameters.

Use this function to customize the UI style of the search text field. You must set cancelButtonStyle.fixedWidth to a suitable and desired width as this affects the placement of the close button to the right of the search text field.
