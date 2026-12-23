---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/CreateAssetMenuAttribute-menuName.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/CreateAssetMenuAttribute-menuName.html"
source_sha256: 6901b9864704ccb77d153090c2877d6a02f203effdb260bfb3f85bd5a33e7556
---

# [CreateAssetMenuAttribute](CreateAssetMenuAttribute.md).menuName

## Declaration

```csharp
public string menuName;
```

### Description

The display name for this type shown in the Assets/Create menu.

As with other menu item code, use a forward-slash ("/") path separator to group items into submenus. For example, specifying a MenuName of "Gameplay/Objective" will cause the menu item for a type to be 'Objective' inside a 'Gameplay' submenu of the Create submenu.  
  
**Note**: Trailing space characters are removed from the menu name string. This means menu items whose names differ only by trailing space characters will be created as the same menu item.
