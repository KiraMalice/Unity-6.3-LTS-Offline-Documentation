---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Handles.MakeBezierPoints.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Handles.MakeBezierPoints.html"
source_sha256: 04db0d315d4b85ea3bc977cddaab815fc7eaa26c2e744927877e38f885b016d2
---

# [Handles](Handles.md).MakeBezierPoints

## Declaration

```csharp
public static Vector3[] MakeBezierPoints(Vector3 startPosition,
Vector3 endPosition,
Vector3 startTangent,
Vector3 endTangent,
int division);
```

### Description

Retuns an array of points to representing the bezier curve.

The `division` argument provides the number of lines used to make the bezier curve.  
  
Additional resources: [Handles.DrawBezier](Handles.DrawBezier.md).

```csharp
using UnityEngine;
using UnityEditor;

// Generates 20 points that define the bezier curve

[CustomEditor(typeof(DrawBezier))]
public class DrawBezierExample : Editor
{
    private Vector3[] points;

    private void OnSceneGUI()
    {
        points = Handles.MakeBezierPoints(
            new Vector3(1.0f,  0.0f,   0.0f),
            new Vector3(-1.0f,  0.0f,   0.0f),
            new Vector3(-1.0f,  0.75f,  0.75f),
            new Vector3(1.0f, -0.75f, -0.75f),
            20);

        Handles.DrawAAPolyLine(points);
    }
}
```

This is the second script:

```csharp
using UnityEngine;

// The class called by the DrawBezierExample

public class DrawBezier : MonoBehaviour
{
    // no script needed, just the class
}
```
