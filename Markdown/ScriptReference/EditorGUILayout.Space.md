---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUILayout.Space.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUILayout.Space.html"
source_sha256: 8497278ef2d2102e754ce1d552fac2309f0ca55b8f4da29abddff80a89445590
---

# [EditorGUILayout](EditorGUILayout.md).Space

## Declaration

```csharp
public static void Space();
```

## Declaration

```csharp
public static void Space(float width);
```

## Declaration

```csharp
public static void Space(float width,
bool expand);
```

### Parameters

| Parameter | Description |
| --- | --- |
| width | The width of the empty space. Use this for horizontal layout. |
| expand | Option passed to enable or disable horizontal expansion. |

### Description

Make a small space between the previous control and the following.

![](../../StaticFiles/ScriptRefImages/InspectorTitlebarUsageSpace.png)
  
*Custom inspector that shows the X,Y,Z,W quaternion components of a transform.*

```csharp
// Create a custom transform inspector that shows the X,Y,Z,W quaternion components
// instead of the rotation angles.

using UnityEditor;
using UnityEngine;

public class EditorGUILayoutSpaceField : EditorWindow
{
    bool fold = true;
    Vector4 rotationComponents;
    Transform selectedTransform;

    [MenuItem("Examples/Space between controls")]
    static void Init()
    {
        EditorWindow window = GetWindow(typeof(EditorGUILayoutSpaceField));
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
