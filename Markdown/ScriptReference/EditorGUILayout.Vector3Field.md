---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUILayout.Vector3Field.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUILayout.Vector3Field.html"
source_sha256: 165ad6d969528314a6a24d9724457472183a87b52375a8750498816867e654cc
---

# [EditorGUILayout](EditorGUILayout.md).Vector3Field

## Declaration

```csharp
public static Vector3 Vector3Field(string label,
Vector3 value,
params GUILayoutOption[] options);
```

## Declaration

```csharp
public static Vector3 Vector3Field(GUIContent label,
Vector3 value,
params GUILayoutOption[] options);
```

### Parameters

| Parameter | Description |
| --- | --- |
| label | Label to display above the field. |
| value | The value to edit. |
| options | An optional list of layout options that specify extra layout properties. Any values passed in here will override settings defined by the `style`.  Additional resources: [GUILayout.Width](GUILayout.Width.md), [GUILayout.Height](GUILayout.Height.md), [GUILayout.MinWidth](GUILayout.MinWidth.md), [GUILayout.MaxWidth](GUILayout.MaxWidth.md), [GUILayout.MinHeight](GUILayout.MinHeight.md), [GUILayout.MaxHeight](GUILayout.MaxHeight.md), [GUILayout.ExpandWidth](GUILayout.ExpandWidth.md), [GUILayout.ExpandHeight](GUILayout.ExpandHeight.md). |

### Returns

**Vector3**
The value entered by the user.

### Description

Make an X, Y & Z field for entering a [Vector3](Vector3.md).

![](../../StaticFiles/ScriptRefImages/EditorGUILayoutVector3Field.png)
  
*Measure the distance between 2 GameObjects or 2 positions in 3D space.*

```csharp
using UnityEditor;
using UnityEngine;

public class EditorGUILayoutVector3Field : UnityEditor.EditorWindow
{
    float distance = 0f;
    Vector3 obj1;
    Vector3 obj2;

    [MenuItem("Examples/Measure Distance between 2 objects")]
    static void Init()
    {
        EditorGUILayoutVector3Field window = (EditorGUILayoutVector3Field)EditorWindow.GetWindow(typeof(EditorGUILayoutVector3Field), true, "My Empty Window");
        window.Show();
    }

    void OnGUI()
    {
        GUILayout.Label("Select an object in the Hierarchy view and click 'Capture Position'");
        EditorGUILayout.BeginHorizontal();
        obj1 = EditorGUILayout.Vector3Field("GameObject 1:", obj1);
        if (GUILayout.Button("Capture Position"))
            obj1 = Selection.activeTransform.position;
        EditorGUILayout.EndHorizontal();

        EditorGUILayout.BeginHorizontal();
        obj2 = EditorGUILayout.Vector3Field("GameObject 2:", obj2);
        if (GUILayout.Button("Capture Position"))
            obj2 = Selection.activeTransform.position;
        EditorGUILayout.EndHorizontal();
        EditorGUILayout.LabelField("Distance:", distance.ToString());
        if (GUILayout.Button("Close"))
            this.Close();
    }

    void OnInspectorUpdate()
    {
        distance = Vector3.Distance(obj1, obj2);
        this.Repaint();
    }
}
```
