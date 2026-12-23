---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUILayout.DropdownButton.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUILayout.DropdownButton.html"
source_sha256: 83c62d59a2ee01ac7438b9487c2dcaf9468cfb219f2f2891782fd35c26289147
---

# [EditorGUILayout](EditorGUILayout.md).DropdownButton

## Declaration

```csharp
public static bool DropdownButton(GUIContent content,
FocusType focusType,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static bool DropdownButton(GUIContent content,
FocusType focusType,
GUIStyle style,
params GUILayoutOption[] options);
```

### Parameters

| Parameter | Description |
| --- | --- |
| content | Text, image and tooltip for this button. |
| focusType | Whether the button should be selectable by keyboard or not. |
| style | Optional style to use. |
| options | An optional list of layout options that specify extra layouting properties. Any values passed in here will override settings defined by the `style`.  Additional resources: [GUILayout.Width](GUILayout.Width.md), [GUILayout.Height](GUILayout.Height.md), [GUILayout.MinWidth](GUILayout.MinWidth.md), [GUILayout.MaxWidth](GUILayout.MaxWidth.md), [GUILayout.MinHeight](GUILayout.MinHeight.md), [GUILayout.MaxHeight](GUILayout.MaxHeight.md), [GUILayout.ExpandWidth](GUILayout.ExpandWidth.md), [GUILayout.ExpandHeight](GUILayout.ExpandHeight.md). |

### Returns

**bool**
`true` when the user clicks the button.

### Description

Make a button that reacts to mouse down, for displaying your own dropdown content.

This control does not do anything but returns true on mouse down when clicked, as opposed to regular buttons that return true on mouse up.  
  
This can be used for buttons that should open a [GenericMenu](GenericMenu.md) or your own custom [EditorWindow](EditorWindow.md) in dropdown form.  
  
When used with a GenericMenu, use GenericMenu.Dropdown and pass the same rect to the method as was used for the button, which you can obtain using [GUILayoutUtility.GetLastRect](GUILayoutUtility.GetLastRect.md). Note that this will only return a valid rect when [EditorGUILayout.DropdownButton](EditorGUILayout.DropdownButton.md) returns false. This happens because the last layout event is not used when the click goes through to open a menu.  
  
When used with a custom EditorWindow, use EditorWindow.ShowAsDropdown and pass the same rect to the method as was used for the button, which you can obtain using [GUILayoutUtility.GetLastRect](GUILayoutUtility.GetLastRect.md).
