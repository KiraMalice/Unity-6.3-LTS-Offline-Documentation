---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GenericMenu.AddDisabledItem.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GenericMenu.AddDisabledItem.html"
source_sha256: 6343050eae1f18d70d1f9c154354cb62c27244f5e9797f387b8a1a2a764c0f67
---

# [GenericMenu](GenericMenu.md).AddDisabledItem

## Declaration

```csharp
public void AddDisabledItem(GUIContent content);
```

### Parameters

| Parameter | Description |
| --- | --- |
| content | The GUIContent to display as a disabled menu item. |

### Description

Add a disabled item to the menu.

The example below shows a context menu with a disabled menu item that can be toggled on and off.  
  
![](../../StaticFiles/ScriptRefImages/AddDisabledItem.png)  
  
Additional resources: [GenericMenu.AddItem](GenericMenu.AddItem.md), [GenericMenu.AddSeparator](GenericMenu.AddSeparator.md).

```csharp
// This example shows how to create a context menu inside a custom EditorWindow,
// where the first menu item toggles whether the second menu item is enabled
// or disabled.

using UnityEngine;
using UnityEditor;

public class MyWindow : EditorWindow
{
    [MenuItem("TestContextMenu/Open Window")]
    public static void Init()
    {
        var window = GetWindow(typeof(MyWindow));
        window.position = new Rect(50, 50, 250, 60);
        window.Show();
    }

    bool item2enabled = false;
    public void Toggle()
    {
        item2enabled = !item2enabled;
        Debug.Log("item2enabled: " + item2enabled);
    }

    public void Item2Callback()
    {
        Debug.Log("Item 2 Selected");
    }

    public void OnGUI()
    {
        Event evt = Event.current;
        Rect contextRect = new Rect(10, 10, 100, 100);

        if (evt.type == EventType.ContextClick)
        {
            Vector2 mousePos = evt.mousePosition;
            if (contextRect.Contains(mousePos))
            {
                // Now create the menu, add items and show it
                GenericMenu menu = new GenericMenu();

                menu.AddItem(new GUIContent("Toggle item 2"), item2enabled, Toggle);
                if (item2enabled)
                {
                    menu.AddItem(new GUIContent("Item 2"), false, Item2Callback);
                }
                else
                {
                    menu.AddDisabledItem(new GUIContent("Item 2"));
                }

                menu.ShowAsContext();

                evt.Use();
            }
        }
    }
}
```

---

## Declaration

```csharp
public void AddDisabledItem(GUIContent content,
bool on);
```

### Parameters

| Parameter | Description |
| --- | --- |
| content | The GUIContent to display as a disabled menu item. |
| on | Specifies whether to show that the item is currently activated (i.e. a tick next to the item in the menu). |

### Description

Add a disabled item to the menu.
