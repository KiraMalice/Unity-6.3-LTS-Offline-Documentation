---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.DropdownMenuEventInfo-localMousePosition.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.DropdownMenuEventInfo-localMousePosition.html"
source_sha256: 65687637ef0e2829b34e3c781abf0f72b3a96e3fdca68f6547992f920cebd56f
---

# [DropdownMenuEventInfo](UIElements.DropdownMenuEventInfo.md).localMousePosition

## Declaration

```csharp
public Vector2 localMousePosition;
```

### Description

The position of the mouse if the event that triggered the dropdown menu to display was a mouse event.

The position is expressed in the coordinate system of the element that received the mouse event.
If the event that triggered the dropdown menu to display was not a mouse event, the value of this property is zero.
