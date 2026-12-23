---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TransformHandle.TransformPoints.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TransformHandle.TransformPoints.html"
source_sha256: 7bcc09b6f500652fca9920b380879e5709ef8b8d9ec582a322adecf80f00c7b2
---

# [TransformHandle](TransformHandle.md).TransformPoints

[Switch to Manual](../Manual/class-TransformHandle.md "Go to TransformHandle Component in the Manual")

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

Note that the positions of the returned points are affected by scale. Use [TransformHandle.TransformDirections](TransformHandle.TransformDirections.md) if you are dealing with direction vectors.  
  
You can perform the opposite conversion, from world to local space using [TransformHandle.InverseTransformPoints](TransformHandle.InverseTransformPoints.md).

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
        transformHandle.TransformPoints(points);
        for (int pointNum = 0; pointNum < kNumPoints; pointNum++)
        {
            Instantiate(someObject, points[pointNum], someObject.transformHandle.rotation);
        }
    }
}
```

Additional resources:[TransformHandle.TransformPoint](TransformHandle.TransformPoint.md), [TransformHandle.InverseTransformPoints](TransformHandle.InverseTransformPoints.md), [TransformHandle.TransformDirections](TransformHandle.TransformDirections.md), [TransformHandle.TransformVectors](TransformHandle.TransformVectors.md).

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

Note that the positions of the returned points are affected by scale. Use [TransformHandle.TransformDirections](TransformHandle.TransformDirections.md) if you are dealing with directions.  
  
You can perform the opposite conversion, from world to local space using [TransformHandle.InverseTransformPoints](TransformHandle.InverseTransformPoints.md).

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
        transformHandle.TransformPoints(points, transformedPoints);
        for (int pointNum = 0; pointNum < kNumPoints; pointNum++)
        {
            Instantiate(someObject, transformedPoints[pointNum], someObject.transform.rotation);
        }
    }
}
```

Additional resources:[TransformHandle.TransformPoint](TransformHandle.TransformPoint.md), [TransformHandle.InverseTransformPoints](TransformHandle.InverseTransformPoints.md), [TransformHandle.TransformDirections](TransformHandle.TransformDirections.md), [TransformHandle.TransformVectors](TransformHandle.TransformVectors.md).
