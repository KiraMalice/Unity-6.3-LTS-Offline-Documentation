---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Toolbars.MainToolbarElement-populateContextMenu.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Toolbars.MainToolbarElement-populateContextMenu.html"
source_sha256: 5c554dbffb9616d1e283186202848246528b53cef81584f5a64eaedecc920a92
---

# [MainToolbarElement](Toolbars.MainToolbarElement.md).populateContextMenu

## Declaration

```csharp
public Action<DropdownMenu> populateContextMenu;
```

### Description

Add content to the context menu that appears when you right-click this toolbar element.

The context menu includes a menu item to hide the toolbar element by default. Use this `Action` to add custom menu items.
