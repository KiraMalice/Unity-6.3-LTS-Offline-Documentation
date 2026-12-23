---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.GenericDropdownMenu.DropDown.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.GenericDropdownMenu.DropDown.html"
source_sha256: c144c3fb9e2f5f2151159826f496a51c3f9ae704999b4062960f03c966d18207
---

# [GenericDropdownMenu](UIElements.GenericDropdownMenu.md).DropDown

## Declaration

```csharp
public void DropDown(Rect position,
UIElements.VisualElement targetElement,
UIElements.DropdownMenuSizeMode dropdownMenuSizeMode);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | The position in the coordinate space of the panel. |
| targetElement | The element determines which root to use as the menu's parent. |
| dropdownMenuSizeMode | Indicates how to format the menu. Refer to [DropdownMenuSizeMode](UIElements.DropdownMenuSizeMode.md) for more information. Defaults to Auto. |

### Description

Displays the menu at the specified position.

The parent element that displays the menu:

- For Editor UI, the parent element is [EditorWindow.rootVisualElement](EditorWindow-rootVisualElement.md).
- For runtime UI, the parent element is [UIDocument.rootVisualElement](UIElements.UIDocument-rootVisualElement.md).

The `dropdownMenuSizeMode` parameter determines the width of the menu.
