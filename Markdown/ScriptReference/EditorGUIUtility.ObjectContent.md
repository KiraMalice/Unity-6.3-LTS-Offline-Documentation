---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUIUtility.ObjectContent.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUIUtility.ObjectContent.html"
source_sha256: bac399d82e42abdf7c353f727590b189a5c6ae0e5b33b0ebacfc9eec00f8f0f6
---

# [EditorGUIUtility](EditorGUIUtility.md).ObjectContent

## Declaration

```csharp
public static GUIContent ObjectContent(Object obj,
Type type);
```

### Description

Return a GUIContent object with the name and icon of an Object.

If the object is null, the icon will be picked according to type.  
  
![](../../StaticFiles/ScriptRefImages/EditorGUIUtilityObjectContent.png)  
*Object Content usage.*

```csharp
// Simple Editor Script that shows the icons of Transform,
// rigidbody and GameObject in 3 buttons.

using UnityEditor;
using UnityEngine;

public class ObjectContentExample : EditorWindow
{
    [MenuItem("Examples/ObjectContent usage")]
    static void Init()
    {
        ObjectContentExample window = (ObjectContentExample)GetWindow(typeof(ObjectContentExample));
        window.Show();
    }

    void OnGUI()
    {
        EditorGUILayout.PrefixLabel("Select a type:");
        EditorGUILayout.BeginHorizontal();
        if (GUILayout.Button(EditorGUIUtility.ObjectContent(null, typeof(Transform)).image))
            DoSomething("Transform");
        if (GUILayout.Button(EditorGUIUtility.ObjectContent(null, typeof(Rigidbody)).image))
            DoSomething("RigidBody");
        if (GUILayout.Button(EditorGUIUtility.ObjectContent(null, typeof(GameObject)).image))
            DoSomething("GameObject");
        EditorGUILayout.EndHorizontal();

        if (GUILayout.Button("Close"))
            this.Close();
    }

    private void DoSomething(string obj)
    {
        Debug.Log("Hello there " + obj + "!");
    }
}
```
