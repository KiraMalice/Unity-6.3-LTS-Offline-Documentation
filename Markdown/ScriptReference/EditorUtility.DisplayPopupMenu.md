---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorUtility.DisplayPopupMenu.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorUtility.DisplayPopupMenu.html"
source_sha256: b5fc1ff10020563dd5e26ad1bd6c48125ff6e9b740eee3a2f5f046b31e212c5f
---

# [EditorUtility](EditorUtility.md).DisplayPopupMenu

## Declaration

```csharp
public static void DisplayPopupMenu(Rect position,
string menuItemPath,
MenuCommand command);
```

### Description

Displays a popup menu.

Menu is shown at position `pos`, generated from a submenu specified by `menuItemPath` using a
[MenuCommand](MenuCommand.md) as menu context.

```csharp
using UnityEditor;
using UnityEngine;
using System.Collections;

// Shows the Assets menu when you right click on the contextRect Rectangle.
public class EditorUtilityDisplayPopupMenu : MonoBehaviour
{
    void OnGUI()
    {
        Event evt = Event.current;
        Rect contextRect = new Rect(10, 10, 100, 100);
        if (evt.type == EventType.ContextClick)
        {
            Vector2 mousePos = evt.mousePosition;
            if (contextRect.Contains(mousePos))
            {
                EditorUtility.DisplayPopupMenu(new Rect(mousePos.x, mousePos.y, 0, 0), "Assets/", null);
                evt.Use();
            }
        }
    }
}
```
