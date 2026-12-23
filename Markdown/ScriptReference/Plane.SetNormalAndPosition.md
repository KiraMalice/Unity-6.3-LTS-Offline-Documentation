---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Plane.SetNormalAndPosition.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Plane.SetNormalAndPosition.html"
source_sha256: 43a8f97716632755bc93f587e440b8986f36fd3eb5a33d77ebf1efff6599eae1
---

# [Plane](Plane.md).SetNormalAndPosition

## Declaration

```csharp
public void SetNormalAndPosition(Vector3 inNormal,
Vector3 inPoint);
```

### Parameters

| Parameter | Description |
| --- | --- |
| inNormal | The plane's normal vector. |
| inPoint | A point that lies on the plane. |

### Description

Sets a plane using a point that lies within it along with a normal to orient it.

Note that the normal must be a *normalised* vector.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    public float fieldLength;
    public float fieldWidth;
    public Plane goalLine1;
    public Plane goalLine2;
    public Plane leftSideLine;
    public Plane rightSideLine;

    void Start()
    {
        // Set up goal lines of a playing field.
        goalLine1.SetNormalAndPosition(Vector3.forward, Vector3.forward * fieldLength / 2);
        goalLine1.SetNormalAndPosition(-Vector3.forward, -Vector3.forward * fieldLength / 2);

        // Set up side lines.
        leftSideLine.SetNormalAndPosition(-Vector3.right, -Vector3.right * fieldWidth / 2);
        rightSideLine.SetNormalAndPosition(Vector3.right, Vector3.right * fieldWidth / 2);
    }
}
```

Additional resources: [Set3Points](Plane.Set3Points.md).
