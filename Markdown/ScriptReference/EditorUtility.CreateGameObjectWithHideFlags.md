---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorUtility.CreateGameObjectWithHideFlags.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorUtility.CreateGameObjectWithHideFlags.html"
source_sha256: abdfa5cf85f51b954cc9fbcade03a45e78fb9f7a2e22bb108d70d784e10ddbbd
---

# [EditorUtility](EditorUtility.md).CreateGameObjectWithHideFlags

## Declaration

```csharp
public static GameObject CreateGameObjectWithHideFlags(string name,
HideFlags flags,
params Type[] components);
```

### Description

Creates a game object with [HideFlags](HideFlags.md) and specified components.

This is very similar to creating a [GameObject](GameObject.md) the usual way, except it
sets the specified [HideFlags](HideFlags.md) immediately.  
  
![](../../StaticFiles/ScriptRefImages/EditorUtility CreateGameObjectWithHideFlags.png)
*Editor Window that shows how does the example looks.*

```csharp
using UnityEngine;
using UnityEditor;

public class CreateGOHideFlagsExample : EditorWindow
{
    string objName = "GameObject";
    int instanceID = 0;
    bool create = true;
    GameObject go = null;
    bool hideHierarchy = false;

    [MenuItem("Example/GameObject Flags")]
    static void Init()
    {
        // Get existing open window or if none, make a new one:
        CreateGOHideFlagsExample window = (CreateGOHideFlagsExample)EditorWindow.GetWindow(typeof(CreateGOHideFlagsExample));
        window.Show();
    }

    void OnGUI()
    {
        create = EditorGUILayout.Toggle("Create a GO:", create);
        GUI.enabled = create;

        objName = EditorGUILayout.TextField("GameObject Name:", objName);
        if (GUILayout.Button("Create"))
        {
            GameObject created = EditorUtility.CreateGameObjectWithHideFlags(objName,
                hideHierarchy ? HideFlags.HideInHierarchy : 0);

            instanceID = created.GetInstanceID();
            Debug.Log("Created GameObject ID: " + instanceID);
        }

        GUI.enabled = !create;

        EditorGUILayout.BeginHorizontal();

        instanceID = EditorGUILayout.IntField("Instance ID:", instanceID);

        if (GUILayout.Button("Search & Update flags"))
        {
            go = null;
            go = EditorUtility.InstanceIDToObject(instanceID) as GameObject;
            if (go)
                go.hideFlags = hideHierarchy ? HideFlags.HideInHierarchy : 0;
        }

        EditorGUILayout.EndHorizontal();

        if (!go)
            EditorGUILayout.LabelField("Object: ", (go == null) ? "No object was found" : go.name);

        GUI.enabled = true;
        hideHierarchy = EditorGUILayout.Toggle("HideInHierarchy", hideHierarchy);
    }

    void OnInspectorUpdate()
    {
        Repaint();
    }
}
```
