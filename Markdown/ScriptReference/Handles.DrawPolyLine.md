---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Handles.DrawPolyLine.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Handles.DrawPolyLine.html"
source_sha256: 4b04d32e4a8897a1211630289950b577539d09a3a3e2e03d15310ba482118f7b
---

# [Handles](Handles.md).DrawPolyLine

## Declaration

```csharp
public static void DrawPolyLine(params Vector3[] points);
```

### Description

Draw a line going through the list of `points`.

**Note:** Use [HandleUtility.GetHandleSize](HandleUtility.GetHandleSize.md) where you might want to have constant screen-sized handles.  
  
![](../../StaticFiles/ScriptRefImages/DrawPolyLine.png)  
*PolyLine that connects all the objects in the Scene View.*

```csharp
// Draw lines between selected GameObjects.

using UnityEditor;
using UnityEngine;
using System.Collections;

[CustomEditor(typeof(DrawPolyLineExample))]
public class PolyLineDraw : Editor
{
    private Vector3[] positions;

    void OnSceneGUI()
    {
        DrawPolyLineExample connectedObjects = target as DrawPolyLineExample;
        if (connectedObjects.objs == null)
        {
            return;
        }

        if (connectedObjects.objs.Length > 0)
        {
            positions = new Vector3[connectedObjects.objs.Length];
        }

        for (var i = 0; i < connectedObjects.objs.Length; i++)
        {
            if (connectedObjects.objs[i])
            {
                positions[i] = connectedObjects.objs[i].transform.position;
            }
            else
            {
                positions[i] = Vector3.zero;
            }
        }

        Handles.DrawPolyLine(positions);
    }
}
```

And the script attached to this handle:

```csharp
using UnityEngine;

public class DrawPolyLineExample : MonoBehaviour
{
    public GameObject[] objs;
}
```
