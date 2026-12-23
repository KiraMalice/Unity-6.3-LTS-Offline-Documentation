---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorUtility.InstanceIDToObject.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorUtility.InstanceIDToObject.html"
source_sha256: b96a3c3a6add325e2455b4338e81d46eb6625ba98cda5928678c2d4486cadb8c
---

**Method group is Obsolete**

# [EditorUtility](EditorUtility.md).InstanceIDToObject

## Declaration

```csharp
Obsolete 


public static Object InstanceIDToObject(int instanceID);
```

### Description

Translates an instance ID to a reference to an object.

If the object is not loaded from disk, loads it from disk.  
  
![](../../StaticFiles/ScriptRefImages/EditorUtilityInstanceIDToObject.png)  
*Editor Window to enter the instance ID and print the name of the object.*

```csharp
using UnityEngine;
using UnityEditor;

public class InstanceIDToObjectExample : EditorWindow
{
    static int id;

    [MenuItem("Example/ID To Name")]
    static void Init()
    {
        // Get existing open window or if none, make a new one:
        InstanceIDToObjectExample window = (InstanceIDToObjectExample)EditorWindow.GetWindow(typeof(InstanceIDToObjectExample));
        window.Show();
    }

    void OnGUI()
    {
        id = EditorGUILayout.IntField("Instance ID:", id);
        if (GUILayout.Button("Find Name"))
        {
            Object obj = EditorUtility.InstanceIDToObject(id);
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
