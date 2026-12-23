---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUI.DropdownButton.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUI.DropdownButton.html"
source_sha256: 817be26faf95ac7d7142fdce5ebda2409d9365128b73ec51b19a775b99515abe
---

# [EditorGUI](EditorGUI.md).DropdownButton

## Declaration

```csharp
public static bool DropdownButton(Rect position,
GUIContent content,
FocusType focusType);
```

## Declaration

```csharp
public static bool DropdownButton(Rect position,
GUIContent content,
FocusType focusType,
GUIStyle style);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | Rectangle on the screen to use for the button. |
| content | Text, image and tooltip for this button. |
| focusType | Whether the button should be selectable by keyboard or not. |
| style | Optional style to use. |

### Returns

**bool**
`true` when the user clicks the button.

### Description

Makes a button that reacts to mouse down, for displaying your own dropdown content.

This control does not do anything but returns true on mouse down when clicked, as opposed to regular buttons that return true on mouse up.  
  
This can be used for buttons that should open a [GenericMenu](GenericMenu.md) or your own custom [EditorWindow](EditorWindow.md) in dropdown form.  
  
When used with a GenericMenu, use GenericMenu.Dropdown and pass the same rect to the method as was used for the button position.  
  
When used with a custom EditorWindow, use EditorWindow.ShowAsDropdown and pass the same rect to the method as was used for the button position.
