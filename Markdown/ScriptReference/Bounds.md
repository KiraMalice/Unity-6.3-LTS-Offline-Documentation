---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Bounds.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Bounds.html"
source_sha256: 5143c47a32340fc7347dfe9ec2ce15d0d021d7ce7897cde422b4f46c577d2b96
---

# Bounds

struct in
UnityEngine

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Represents an axis aligned bounding box.

An axis-aligned bounding box, or AABB for short, is a box aligned with coordinate axes and fully enclosing
some object. Because the box is never rotated with respect to the axes, it can be defined by just its
[center](Bounds-center.md) and [extents](Bounds-extents.md), or alternatively by [min](Bounds-min.md) and [max](Bounds-max.md) points.  
  
`Bounds` is used by [Collider.bounds](Collider-bounds.md), [Mesh.bounds](Mesh-bounds.md) and [Renderer.bounds](Renderer-bounds.md).

```csharp
using UnityEngine;

public class BoundsVisualizer : MonoBehaviour
{
    public Bounds bounds;

    void Start()
    {
        // Example bounds setup if not assigned
        if (bounds.size == Vector3.zero)
            bounds = new Bounds(transform.position, Vector3.one);
    }

    void Update()
    {
        DrawBounds(bounds, Color.red);
    }

    void DrawBounds(Bounds b, Color color)
    {
        Vector3 min = b.min;
        Vector3 max = b.max;

        Vector3[] corners = new Vector3[8];
        // Bottom
        corners[0] = new Vector3(min.x, min.y, min.z);
        corners[1] = new Vector3(max.x, min.y, min.z);
        corners[2] = new Vector3(max.x, min.y, max.z);
        corners[3] = new Vector3(min.x, min.y, max.z);
        // Top
        corners[4] = new Vector3(min.x, max.y, min.z);
        corners[5] = new Vector3(max.x, max.y, min.z);
        corners[6] = new Vector3(max.x, max.y, max.z);
        corners[7] = new Vector3(min.x, max.y, max.z);

        // Bottom rectangle
        Debug.DrawLine(corners[0], corners[1], color);
        Debug.DrawLine(corners[1], corners[2], color);
        Debug.DrawLine(corners[2], corners[3], color);
        Debug.DrawLine(corners[3], corners[0], color);

        // Top rectangle
        Debug.DrawLine(corners[4], corners[5], color);
        Debug.DrawLine(corners[5], corners[6], color);
        Debug.DrawLine(corners[6], corners[7], color);
        Debug.DrawLine(corners[7], corners[4], color);

        // Vertical edges
        Debug.DrawLine(corners[0], corners[4], color);
        Debug.DrawLine(corners[1], corners[5], color);
        Debug.DrawLine(corners[2], corners[6], color);
        Debug.DrawLine(corners[3], corners[7], color);
    }
}
```

### Properties

| Property | Description |
| --- | --- |
| [center](Bounds-center.md) | The center of the bounding box. |
| [extents](Bounds-extents.md) | The extents of the Bounding Box. This is always half of the size of the Bounds. |
| [max](Bounds-max.md) | The maximal point of the box. This is always equal to center+extents. |
| [min](Bounds-min.md) | The minimal point of the box. This is always equal to center-extents. |
| [size](Bounds-size.md) | The total size of the box. This is always twice as large as the extents. |

### Constructors

| Constructor | Description |
| --- | --- |
| [Bounds](Bounds-ctor.md) | Creates a new Bounds. |

### Public Methods

| Method | Description |
| --- | --- |
| [ClosestPoint](Bounds.ClosestPoint.md) | The closest point on the bounding box. |
| [Contains](Bounds.Contains.md) | Is point contained in the bounding box? |
| [Encapsulate](Bounds.Encapsulate.md) | Grows the Bounds to include the point. |
| [Expand](Bounds.Expand.md) | Expand the bounds by: size + (amount \* 2) along each side. |
| [IntersectRay](Bounds.IntersectRay.md) | Does ray intersect this bounding box? |
| [Intersects](Bounds.Intersects.md) | Does another bounding box intersect with this bounding box? |
| [SetMinMax](Bounds.SetMinMax.md) | Sets the bounds to the min and max value of the box. |
| [SqrDistance](Bounds.SqrDistance.md) | The smallest squared distance between the point and this bounding box. |
| [ToString](Bounds.ToString.md) | Returns a formatted string for the bounds. |
