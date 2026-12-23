---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Plane.GetSide.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Plane.GetSide.html"
source_sha256: 0b1fafd27b2703d4c374def55839e4af5ac969c995ac2fb53c25b3e47eb0063b
---

# [Plane](Plane.md).GetSide

## Declaration

```csharp
public bool GetSide(Vector3 point);
```

### Description

Is a point on the positive side of the plane?

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    public Plane goalLine1;
    public Plane goalLine2;
    public Plane leftSideLine;
    public Plane rightSideLine;

    int GoalScored(Vector3 ballPos)
    {
        // If the ball is within the sidelines...
        if (!leftSideLine.GetSide(ballPos) && !rightSideLine.GetSide(ballPos))
        {
            // If the ball is over goal line 1 then it's a goal for team 1...
            if (goalLine1.GetSide(ballPos))
            {
                return 1;
            }
            // ...else if the ball is over goal line 2 then it's a goal for team 2.
            else if (goalLine2.GetSide(ballPos))
            {
                return 2;
            }
        }

        // Otherwise, it isn't a goal for either team.
        return 0;
    }
}
```
