---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GenericMenu.AddItem.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GenericMenu.AddItem.html"
source_sha256: 1c55513354099e7ccafdd2165fed7bb7688fd96bdc0635c438b7a00a69d6d4b3
---

# [GenericMenu](GenericMenu.md).AddItem

## Declaration

```csharp
public void AddItem(GUIContent content,
bool on,
GenericMenu.MenuFunction func);
```

### Parameters

| Parameter | Description |
| --- | --- |
| content | The GUIContent to add as a menu item. |
| on | Specifies whether to show the item is currently activated (i.e. a tick next to the item in the menu). |
| func | The function to call when the menu item is selected. |

### Description

Add an item to the menu.

Additional resources: [GenericMenu.AddDisabledItem](GenericMenu.AddDisabledItem.md), [GenericMenu.AddSeparator](GenericMenu.AddSeparator.md).

---

## Declaration

```csharp
public void AddItem(GUIContent content,
bool on,
GenericMenu.MenuFunction2 func,
object userData);
```

### Parameters

| Parameter | Description |
| --- | --- |
| content | The GUIContent to add as a menu item. |
| on | Specifies whether to show the item is currently activated (i.e. a tick next to the item in the menu). |
| func | The function to call when the menu item is selected. |
| userData | The data to pass to the function called when the item is selected. |

### Description

Add an item to the menu.

Additional resources: [GenericMenu.AddDisabledItem](GenericMenu.AddDisabledItem.md), [GenericMenu.AddSeparator](GenericMenu.AddSeparator.md).

```csharp
// This example shows how to create a context menu inside a custom EditorWindow.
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

    public void Callback(object obj)
    {
        Debug.Log("Selected: " + obj);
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

                menu.AddItem(new GUIContent("MenuItem1"), false, Callback, "item 1");
                menu.AddItem(new GUIContent("MenuItem2"), false, Callback, "item 2");
                menu.AddSeparator("");
                menu.AddItem(new GUIContent("SubMenu/MenuItem3"), false, Callback, "item 3");
                menu.AddItem(new GUIContent("SubMenu/MenuItem4"), false, Callback, "item 4");
                menu.AddItem(new GUIContent("SubMenu/MenuItem5"), false, Callback, "item 5");
                menu.AddSeparator("SubMenu/");
                menu.AddItem(new GUIContent("SubMenu/MenuItem6"), false, Callback, "item 6");

                menu.ShowAsContext();

                evt.Use();
            }
        }
    }
}
```

```csharp
// This example shows how to create a context menu inside a custom EditorWindow.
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
