---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUI.LargeSplitButtonWithDropdownList.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUI.LargeSplitButtonWithDropdownList.html"
source_sha256: 4d941d2efb5cd496a30f866cfbb24cc0eca641c01cad2272e9337e8073d93fc9
---

# [EditorGUI](EditorGUI.md).LargeSplitButtonWithDropdownList

## Declaration

```csharp
public static bool LargeSplitButtonWithDropdownList(GUIContent content,
string[] buttonNames,
GenericMenu.MenuFunction2 callback,
bool disableMainButton);
```

### Parameters

| Parameter | Description |
| --- | --- |
| content | Text, image and tooltip the button displays. |
| buttonNames | The list of options in the dropdown menu. |
| callback | The callback to fire when a dropdown menu item is selected. |
| disableMainButton | Whether to disable the button. The default value is `false`. |

### Returns

**bool**
`true` when the user clicks the button.

### Description

Creates a large button that contains a regular button section and an arrow to open a dropdown menu.

When the user selects the button section the method returns true. When the user selects the dropdown arrow a dropdown menu appears. When the user selects an item in the dropdown menu, `callback` is fired with the selected menu item as input.
