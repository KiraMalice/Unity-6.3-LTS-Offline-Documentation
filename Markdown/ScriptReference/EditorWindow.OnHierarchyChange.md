---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorWindow.OnHierarchyChange.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorWindow.OnHierarchyChange.html"
source_sha256: 83675c3465945e8341f2974e178e9a5d108f6faf5522189593ccc38cceeb98b2
---

# [EditorWindow](EditorWindow.md).OnHierarchyChange()

## Declaration

```csharp

```

### Description

Handler for message that is sent when an object or group of objects in the hierarchy changes.

Actions that trigger this message include creating, renaming, reparenting, or destroying objects in the current hierarchy, as well as loading, unloading, renaming, or reordering loaded Scenes. Note that the message is not sent immediately in response to these actions, but rather during the next update of the editor application.  
  
Actions taken with objects that have [HideFlags.HideInHierarchy](HideFlags.HideInHierarchy.md) set will not cause this message to be sent, but changing [Object.hideFlags](Object-hideFlags.md) will.  
  
The [OnHierarchyChange](EditorWindow.OnHierarchyChange.md)() is added to the Unity editor. Adding a new GameObject
into the Scene, or changing the position of a GameObject in the Inspector will be
observed by [OnHierarchyChange](EditorWindow.OnHierarchyChange.md)().
Similarly, changes to the rotation and scale will be seen.  
  
![](../../StaticFiles/ScriptRefImages/EditorWindowOnHierarchyChange.gif)  
*An animation showing how the OnHierarchyChange can be used.*  
  
Additional resources: EditorApplication.hierarchyChange  
  
The following example script created an [EditorWindow](EditorWindow.md) that monitors the number of objects and updates whenever the hierarchy changes. Copy it into a file called HierarchyMonitorWindow.cs and put it in a folder called Editor.

```csharp
using UnityEditor;
using UnityEngine;
using UnityEngine.UIElements;

class HierarchyMonitorWindow : EditorWindow
{
    [MenuItem("Examples/Hierarchy Monitor")]
    static void CreateWindow()
    {
        EditorWindow.GetWindow<HierarchyMonitorWindow>();
    }

    [SerializeField]
    int m_NumberVisible;

    void OnEnable()
    {
        titleContent.text = "Hierarchy Monitor";
        // Manually call the event handler when the window is first loaded so its contents are up-to-date.
        OnHierarchyChange();
    }

    void OnHierarchyChange()
    {
        var all = Resources.FindObjectsOfTypeAll(typeof(GameObject));
        m_NumberVisible = CountVisibleObjects(all);
        var label = rootVisualElement.Q<Label>();
        if (label != null)
            label.text = $"There are currently {m_NumberVisible} GameObjects visible in the hierarchy.";
    }

    int CountVisibleObjects(Object[] objects)
    {
        int count = 0;
        foreach (var obj in objects)
        {
            var gameObject = obj as GameObject;
            if (gameObject != null && (gameObject.hideFlags & HideFlags.HideInHierarchy) != HideFlags.HideInHierarchy)
            {
                count++;
            }
        }
        return count;
    }

    void CreateGUI()
    {
        var label = new Label($"There are currently {m_NumberVisible} GameObjects visible in the hierarchy.");
        rootVisualElement.Add(label);
    }
}
```

Another simple example.

```csharp
using UnityEngine;
using UnityEditor;
using UnityEngine.UIElements;

public class OnHierarchyChangeExample : EditorWindow
{
    static int count = 0;

    [MenuItem("Examples/OnHierarchyChange Example")]
    static void Init()
    {
        OnHierarchyChangeExample window = (OnHierarchyChangeExample)GetWindow(typeof(OnHierarchyChangeExample));
        window.Show();
    }

    void OnHierarchyChange()
    {
        count += 1;
    }

    void CreateGUI()
    {
        var label = new Label();
        rootVisualElement.Add(label);

        label.schedule.Execute(() =>
        {
            label.text = $"OnHierarchyChange: {count}";
        }).Every(10);
    }
}
```
