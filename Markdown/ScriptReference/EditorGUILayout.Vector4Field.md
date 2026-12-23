---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorGUILayout.Vector4Field.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorGUILayout.Vector4Field.html"
source_sha256: fd1736df13f99ea325c3312279c1e970037b656e979002f4ade126d69f583251
---

# [EditorGUILayout](EditorGUILayout.md).Vector4Field

## Declaration

```csharp
public static Vector4 Vector4Field(string label,
Vector4 value,
params GUILayoutOption[] options);
```

### Parameters

| Parameter | Description |
| --- | --- |
| label | Label to display above the field. |
| value | The value to edit. |
| options | An optional list of layout options that specify extra layout properties. Any values passed in here will override settings defined by the `style`.  Additional resources: [GUILayout.Width](GUILayout.Width.md), [GUILayout.Height](GUILayout.Height.md), [GUILayout.MinWidth](GUILayout.MinWidth.md), [GUILayout.MaxWidth](GUILayout.MaxWidth.md), [GUILayout.MinHeight](GUILayout.MinHeight.md), [GUILayout.MaxHeight](GUILayout.MaxHeight.md), [GUILayout.ExpandWidth](GUILayout.ExpandWidth.md), [GUILayout.ExpandHeight](GUILayout.ExpandHeight.md). |

### Returns

**Vector4**
The value entered by the user.

### Description

Make an X, Y, Z & W field for entering a [Vector4](Vector4.md).

![](../../StaticFiles/ScriptRefImages/ModifyQuaternionDirectly.png)
  
*Modify X,Y,Z and W values directly of a GameObject.*

```csharp
using UnityEngine;
using UnityEditor;

public class ModifyQuaternionDirectly : UnityEditor.EditorWindow
{
    Quaternion quat;
    public Vector4 value;

    [MenuItem("Examples/Modify internal Quaternion")]
    static void Init()
    {
        ModifyQuaternionDirectly window = (ModifyQuaternionDirectly)EditorWindow.GetWindow(typeof(ModifyQuaternionDirectly), true, "My Empty Window");
        window.Show();
    }

    void OnGUI()
    {
        value = EditorGUILayout.Vector4Field("Components:", value);
        if (GUILayout.Button("Capture Rotation"))
            value = QuaternionToVector4(Selection.activeTransform.rotation);

        if (GUILayout.Button("Close"))
            this.Close();
    }

    static Vector4 QuaternionToVector4(Quaternion rot)
    {
        return new Vector4(rot.x, rot.y, rot.z, rot.w);
    }
}
```
