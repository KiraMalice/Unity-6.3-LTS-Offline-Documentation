---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUI.BoundsField.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUI.BoundsField.html"
source_sha256: e0bcedd064c343d226343ea4f3862cecb4ee7257984227ed26d03d120ff30cb2
---

# [EditorGUI](EditorGUI.md).BoundsField

## Declaration

```csharp
public static Bounds BoundsField(Rect position,
Bounds value);
```

## Declaration

```csharp
public static Bounds BoundsField(Rect position,
GUIContent label,
Bounds value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | Rectangle on the screen to use for the field. |
| label | Optional label to display above the field. |
| value | The value to edit. |

### Returns

**Bounds**
The value entered by the user.

### Description

Makes Center and Extents field for entering a [Bounds](Bounds.md).

![](../../StaticFiles/ScriptRefImages/EditorGUIBoundsField.png)
  
*Bounds field in an Editor Window.*  
  
See also [Extending the editor](../Manual/ExtendingTheEditor.md).

```csharp
using UnityEngine;
using UnityEditor;


// Simple script that shows radius of bounds of selected MeshFilter

class EditorGUILayoutBoundsField : EditorWindow
{
    float radius = 0;
    Bounds bounds;

    [MenuItem("Examples/Show Radius of mesh bounds")]
    static void Init()
    {
        var window = GetWindow<EditorGUILayoutBoundsField>();
        window.Show();
    }

    void OnGUI()
    {
        GUILayout.Label("Select a mesh in the Hierarchy view and click 'Capture Bounds'");
        EditorGUILayout.BeginHorizontal();
        bounds = EditorGUILayout.BoundsField("Mesh bounds:", bounds);

        if (GUILayout.Button("Capture Bounds") && Selection.activeTransform)
        {
            MeshFilter meshFilter = Selection.activeTransform.GetComponentInChildren<MeshFilter>();
            if (meshFilter)
            {
                bounds = meshFilter.sharedMesh.bounds;
            }
        }
        EditorGUILayout.EndHorizontal();

        EditorGUILayout.LabelField("Radius:", bounds.size.magnitude.ToString());
        if (GUILayout.Button("Close"))
        {
            this.Close();
        }
    }
}
```
