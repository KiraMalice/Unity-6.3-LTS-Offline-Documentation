---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Handles-color.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Handles-color.html"
source_sha256: a5dfc56d88fb224694aadf0ed2b0732d5bd94146400752bd5cac389ba831093c
---

# [Handles](Handles.md).color

## Declaration

```csharp
public static Color color;
```

### Description

Sets the color of handles. Color is a persistent state and affects any handles drawn after it is set. Use [DrawingScope](Handles.DrawingScope.md) to set the color for a block of handles without affecting the color of other handles.

![](../../StaticFiles/ScriptRefImages/SliderHandle.png)
  
*White cone that points to 0,0,0.*

```csharp
// Name this script "SliderHandleEditor"
using UnityEngine;
using System.Collections;
using UnityEditor;

[CustomEditor(typeof(SliderHandle))]
public class SliderHandleEditor : Editor
{
    // Simple script that creates a Slide Handle that
    // allows you to drag a 'look at' point along the X axis

    void OnSceneGUI()
    {
        SliderHandle t = (target as SliderHandle);

        // Set the colour of the next handle to be drawn:
        Handles.color = Color.magenta;

        EditorGUI.BeginChangeCheck();
        Vector3 lookTarget = Handles.Slider(t.lookTarget, new Vector3(1, 0, 0), 2, Handles.ConeHandleCap, 0.1f);
        if (EditorGUI.EndChangeCheck())
        {
            Undo.RecordObject(target, "Changed Slider Look Target");
            t.lookTarget = lookTarget;
            t.Update();
        }
    }
}
```

And the script attached to this GameObject:

```csharp
// Name this script "SliderHandle"
using UnityEngine;
using System.Collections;

[ExecuteInEditMode]
public class SliderHandle : MonoBehaviour
{
    public Vector3 lookTarget = new Vector3(0, 0, 0);

    public void Update()
    {
        transform.LookAt(lookTarget);
    }
}
```
