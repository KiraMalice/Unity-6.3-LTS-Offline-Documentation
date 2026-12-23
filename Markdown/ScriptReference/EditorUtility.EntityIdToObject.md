---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorUtility.EntityIdToObject.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorUtility.EntityIdToObject.html"
source_sha256: bc9c278805d21dd9b6889043c84b33a92369bac2fa7fbb31b303cd3c6e24b139
---

# [EditorUtility](EditorUtility.md).EntityIdToObject

## Declaration

```csharp
public static Object EntityIdToObject(EntityId entityId);
```

### Description

Translates an EntityId to a reference to an object.

If the object is not loaded from disk, loads it from disk.  
  
![](../../StaticFiles/ScriptRefImages/EditorUtilityEntityIdToObject.png)  
*Editor Window to find an object, whose EntityId we will use to get and print the name of the object.*

```csharp
using UnityEngine;
using UnityEditor;

public class EntityIdToObjectExample : EditorWindow
{
    static Object source;

    [MenuItem("Example/ID To Name")]
    static void Init()
    {
        // Get existing open window or if none, make a new one:
        EntityIdToObjectExample window = (EntityIdToObjectExample)EditorWindow.GetWindow(typeof(EntityIdToObjectExample));
        window.Show();
    }

    void OnGUI()
    {
        source = EditorGUILayout.ObjectField("Entity Id:", source, typeof(Object), true);
        var id = source ? source.GetEntityId() : EntityId.None;
        if (GUILayout.Button("Find Name"))
        {
            Object obj = EditorUtility.EntityIdToObject(id);
            if (!obj)
                Debug.LogError("No object could be found with instance id: " + id);
            else
                Debug.Log("Object's name: " + obj.name);
        }
    }

    void OnInspectorUpdate()
    {
        Repaint();
    }
}
```
