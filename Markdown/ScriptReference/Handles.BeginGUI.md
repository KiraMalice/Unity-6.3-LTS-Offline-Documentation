---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Handles.BeginGUI.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Handles.BeginGUI.html"
source_sha256: 19a4e546bfab60ee6b36f3410a5f3b4555a5cf3f26c2bc5d839478827e0049da
---

# [Handles](Handles.md).BeginGUI

## Declaration

```csharp
public static void BeginGUI();
```

### Description

Begin a 2D GUI block inside the 3D handle GUI.

The start of a [GUILayout](GUILayout.md) sequence of function calls.
As expected the [EndGUI](Handles.EndGUI.md) is used to close these.  
  
Additional resources: [Handles.EndGUI](Handles.EndGUI.md).  
  
![](../../StaticFiles/ScriptRefImages/BeginEndGUI2.png)  
*GUI in the Scene View.*

```csharp
// Change the transform values for the selected object.
// When selected this script starts and the handleExample is managed.
// The HandlesGUI.BeginGUI() and EndGUI() functions allow the shieldArea
// to be changed back to five, which is the starting value.

using UnityEditor;
using UnityEngine;

[CustomEditor(typeof(HandleExample))]
class HandleExampleEditor : Editor
{
    protected virtual void OnSceneGUI()
    {
        HandleExample handleExample = (HandleExample)target;

        if (handleExample == null)
        {
            return;
        }

        Handles.color = Color.yellow;

        GUIStyle style = new GUIStyle();
        style.normal.textColor = Color.green;

        Vector3 position = handleExample.transform.position + Vector3.up * 2f;
        string posString = position.ToString();

        Handles.Label(position,
            posString + "\nShieldArea: " +
            handleExample.shieldArea.ToString(),
            style
        );

        Handles.BeginGUI();
        if (GUILayout.Button("Reset Area", GUILayout.Width(100)))
        {
            handleExample.shieldArea = 5;
        }
        Handles.EndGUI();

        Handles.DrawWireArc(
            handleExample.transform.position,
            handleExample.transform.up,
            -handleExample.transform.right,
            180,
            handleExample.shieldArea);

        handleExample.shieldArea =
            Handles.ScaleValueHandle(handleExample.shieldArea,
                handleExample.transform.position + handleExample.transform.forward * handleExample.shieldArea,
                handleExample.transform.rotation,
                1, Handles.ConeHandleCap, 1);
    }
}
```

Add a script that specifies the object that can be animated
in the SceneView.

```csharp
using UnityEngine;

[ExecuteInEditMode]
public class HandleExample : MonoBehaviour
{
    public float shieldArea = 5.0f;
}
```
