---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Handles.ScaleSlider.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Handles.ScaleSlider.html"
source_sha256: 70b9db394304a4312f303f955d800a303470d1145ab7137a59c3f54e1f3df479
---

# [Handles](Handles.md).ScaleSlider

## Declaration

```csharp
public static float ScaleSlider(float scale,
Vector3 position,
Vector3 direction,
Quaternion rotation,
float size,
float snap);
```

## Declaration

```csharp
public static float ScaleSlider(int id,
float scale,
Vector3 position,
Vector3 direction,
Quaternion rotation,
float size,
float snap);
```

### Parameters

| Parameter | Description |
| --- | --- |
| scale | The value the user can modify. |
| position | The position of the handle in the space of [Handles.matrix](Handles-matrix.md). |
| direction | The direction of the handle in the space of [Handles.matrix](Handles-matrix.md). |
| rotation | The rotation of the handle in the space of [Handles.matrix](Handles-matrix.md). |
| size | The size of the handle in the space of [Handles.matrix](Handles-matrix.md). Use [HandleUtility.GetHandleSize](HandleUtility.GetHandleSize.md) if you want a constant screen-space size. |
| snap | The snap increment. See [Handles.SnapValue](Handles.SnapValue.md). |
| id | The control ID of the handle. |

### Returns

**float**
The new value modified by the user's interaction with the handle. If the user has not moved the handle, it will return the same value as you passed into the function.

### Description

Make a directional scale slider.

This method will draw a 3D-draggable handle on the screen that looks like one axis on Unity's built-in scale tool. The handle will stretch and will scale a single float up and down.  
  
![](../../StaticFiles/ScriptRefImages/ScaleSliderHandle.png)  
*Scale slider handle in the Scene View.*  
  
Add the following script to your Assets folder as ScaleSliderExample.cs and add the ScaleSliderExample component to an object in a Scene.

```csharp
using UnityEngine;

[ExecuteInEditMode]
public class ScaleSliderExample : MonoBehaviour
{
    public float scale { get { return m_Scale; } set { m_Scale = value; } }
    [SerializeField]
    private float m_Scale = 1f;

    public virtual void Update()
    {
        transform.localScale = new Vector3(scale, 1f, 1f);
    }
}
```

Add the following script to Assets/Editor as ScaleSliderExampleEditor.cs and select the object with the ScaleSliderExample component.

```csharp
using UnityEditor;
using UnityEngine;

[CustomEditor(typeof(ScaleSliderExample)), CanEditMultipleObjects]
public class ScaleSliderExampleEditor : Editor
{
    public void OnSceneGUI()
    {
        ScaleSliderExample example = (ScaleSliderExample)target;

        float size = HandleUtility.GetHandleSize(example.transform.position) * 1f;
        float snap = 0.5f;

        EditorGUI.BeginChangeCheck();
        float scale = Handles.ScaleSlider(example.scale, example.transform.position, example.transform.right, example.transform.rotation, size, snap);
        if (EditorGUI.EndChangeCheck())
        {
            Undo.RecordObject(target, "Change Scale Value");
            example.scale = scale;
            example.Update();
        }
    }
}
```
