---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Handles.DrawDottedLine.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Handles.DrawDottedLine.html"
source_sha256: 1c309d69ad0481e16fa317b3dbd488a7f0cc921661cd4bd01495c37e14ba84de
---

# [Handles](Handles.md).DrawDottedLine

## Declaration

```csharp
public static void DrawDottedLine(Vector3 p1,
Vector3 p2,
float screenSpaceSize);
```

### Parameters

| Parameter | Description |
| --- | --- |
| p1 | The start point. |
| p2 | The end point. |
| screenSpaceSize | The size in pixels for the lengths of the line segments and the gaps between them. |

### Description

Draw a dotted line from **p1** to **p2**.

![](../../StaticFiles/ScriptRefImages/DrawDottedLine.png)
  
*Draw Line in the Scene View.*

```csharp
// Draw lines to the connected game objects that a script has.
// If the target object doesn't have any game objects attached
// then it draws a line from the object to (0, 0, 0).

using UnityEditor;
using UnityEngine;

[CustomEditor(typeof(ConnectedObjectsExample))]
class ConnectLineHandleExample : Editor
{
    float dashSize = 4.0f;
    void OnSceneGUI()
    {
        ConnectedObjectsExample connectedObjects = target as ConnectedObjectsExample;
        if (connectedObjects.objs == null)
            return;

        Vector3 center = connectedObjects.transform.position;
        for (int i = 0; i < connectedObjects.objs.Length; i++)
        {
            GameObject connectedObject = connectedObjects.objs[i];
            if (connectedObject)
            {
                Handles.DrawDottedLine(center, connectedObject.transform.position, dashSize);
            }
            else
            {
                Handles.DrawDottedLine(center, Vector3.zero, dashSize);
            }
        }
    }
}
```

And the script attached to this Handle:

```csharp
using UnityEngine;
using System.Collections;

public class ConnectedObjectsExample : MonoBehaviour
{
    public GameObject[] objs = null;
}
```
