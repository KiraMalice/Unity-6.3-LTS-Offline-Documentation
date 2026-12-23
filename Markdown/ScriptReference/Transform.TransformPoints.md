---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Transform.TransformPoints.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Transform.TransformPoints.html"
source_sha256: a956bfdfb8db566401ebaa23a30521b95d236842a8b2cbd9dac8a687c6ce9ee1
---

# [Transform](Transform.md).TransformPoints

[Switch to Manual](../Manual/class-Transform.md "Go to Transform Component in the Manual")

## Declaration

```csharp
public void TransformPoints(Span<Vector3> positions);
```

### Parameters

| Parameter | Description |
| --- | --- |
| positions | The positions of the points to be transformed, each is replaced by the transformed version. |

### Description

Transforms multiple points from local space to world space overwriting each original point with the transformed version.

Note that the positions of the returned points are affected by scale. Use [Transform.TransformDirections](Transform.TransformDirections.md) if you are dealing with direction vectors.  
  
You can perform the opposite conversion, from world to local space using [Transform.InverseTransformPoints](Transform.InverseTransformPoints.md).

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    public GameObject someObject;

    const int kNumPoints = 100;

    void Start()
    {
        // Instantiate 100 objects to the right of the current object
        Vector3[] points = new Vector3[kNumPoints];
        for (int pointNum = 0; pointNum < kNumPoints; pointNum++)
        {
            points[pointNum] = Vector3.right * pointNum;
        }
        transform.TransformPoints(points);
        for (int pointNum = 0; pointNum < kNumPoints; pointNum++)
        {
            Instantiate(someObject, points[pointNum], someObject.transform.rotation);
        }
    }
}
```

Additional resources:[Transform.TransformPoint](Transform.TransformPoint.md), [Transform.InverseTransformPoints](Transform.InverseTransformPoints.md), [Transform.TransformDirections](Transform.TransformDirections.md), [Transform.TransformVectors](Transform.TransformVectors.md).

---

## Declaration

```csharp
public void TransformPoints(ReadOnlySpan<Vector3> positions,
Span<Vector3> transformedPositions);
```

### Parameters

| Parameter | Description |
| --- | --- |
| positions | The positions of the points to be transformed, these vectors are not modified by the function unless the `transformedPositions` span overlaps. |
| transformedPositions | Receives the transformed positions of each point, must be the same length as `positions` otherwise an exception will be thrown. If this span overlaps `positions` other than representing the exact same elements the behaviour is undefined. |

### Description

Transforms multiple points from local space to world space writing the transformed points to a possibly different location.

Note that the positions of the returned points are affected by scale. Use [Transform.TransformDirections](Transform.TransformDirections.md) if you are dealing with directions.  
  
You can perform the opposite conversion, from world to local space using [Transform.InverseTransformPoints](Transform.InverseTransformPoints.md).

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    public GameObject someObject;

    const int kNumPoints = 100;

    void Start()
    {
        // Instantiate 100 objects to the right of the current object
        Vector3[] points = new Vector3[kNumPoints];
        for (int pointNum = 0; pointNum < kNumPoints; pointNum++)
        {
            points[pointNum] = Vector3.right * pointNum;
        }
        Vector3[] transformedPoints = new Vector3[kNumPoints];
        transform.TransformPoints(points, transformedPoints);
        for (int pointNum = 0; pointNum < kNumPoints; pointNum++)
        {
            Instantiate(someObject, transformedPoints[pointNum], someObject.transform.rotation);
        }
    }
}
```

Additional resources:[Transform.TransformPoint](Transform.TransformPoint.md), [Transform.InverseTransformPoints](Transform.InverseTransformPoints.md), [Transform.TransformDirections](Transform.TransformDirections.md), [Transform.TransformVectors](Transform.TransformVectors.md).
