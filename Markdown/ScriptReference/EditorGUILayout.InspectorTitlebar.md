---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUILayout.InspectorTitlebar.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUILayout.InspectorTitlebar.html"
source_sha256: afc43e3a3351f7ec8939ec56327073077e4edd06105c79e81b6362514c5bf7c9
---

# [EditorGUILayout](EditorGUILayout.md).InspectorTitlebar

## Declaration

```csharp
public static bool InspectorTitlebar(bool foldout,
Object targetObj);
```

## Declaration

```csharp
public static bool InspectorTitlebar(bool foldout,
Object[] targetObjs);
```

### Parameters

| Parameter | Description |
| --- | --- |
| foldout | The foldout state shown with the arrow. |
| targetObj | The object (for example a component) or objects that the titlebar is for. |

### Returns

**bool**
The foldout state selected by the user.

### Description

Make an inspector-window-like titlebar.

![](../../StaticFiles/ScriptRefImages/InspectorTitlebarUsage.png)
  
*Create a custom inspector that shows the X,Y,Z,W quaternion components on the rotation.*

```csharp
// Create a custom transform inspector that shows the X,Y,Z,W
// quaternion components instead of the rotation angles.

using UnityEditor;
using UnityEngine;

public class InspectorTitlebarExample : EditorWindow
{
    bool      fold = true;
    Vector4   rotationComponents;
    Transform selectedTransform;

    [MenuItem("Examples/Inspector Titlebar")]
    static void Init()
    {
        var window = GetWindow(typeof(InspectorTitlebarExample));
        window.Show();
    }

    void OnGUI()
    {
        if (Selection.activeGameObject)
        {
            selectedTransform = Selection.activeGameObject.transform;

            fold = EditorGUILayout.InspectorTitlebar(fold, selectedTransform);
            if (fold)
            {
                selectedTransform.position =
                    EditorGUILayout.Vector3Field("Position", selectedTransform.position);
                EditorGUILayout.Space();
                rotationComponents =
                    EditorGUILayout.Vector4Field("Detailed Rotation",
                        QuaternionToVector4(selectedTransform.localRotation));
                EditorGUILayout.Space();
                selectedTransform.localScale =
                    EditorGUILayout.Vector3Field("Scale", selectedTransform.localScale);
            }

            selectedTransform.localRotation = ConvertToQuaternion(rotationComponents);
            EditorGUILayout.Space();
        }
    }

    Quaternion ConvertToQuaternion(Vector4 v4)
    {
        return new Quaternion(v4.x, v4.y, v4.z, v4.w);
    }

    Vector4 QuaternionToVector4(Quaternion q)
    {
        return new Vector4(q.x, q.y, q.z, q.w);
    }

    void OnInspectorUpdate()
    {
        this.Repaint();
    }
}
```

The titlebar has an arrow for folding out, a help icon, and a settings menu that depends on the type of the object supplied.
