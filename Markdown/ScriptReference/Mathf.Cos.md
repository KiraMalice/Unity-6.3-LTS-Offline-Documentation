---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mathf.Cos.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mathf.Cos.html"
source_sha256: b1d988133d1adf2d26505e2be5b2570e2531bc7277fc4bae927561190dc8b029
---

# [Mathf](Mathf.md).Cos

[Switch to Manual](../Manual/class-Mathf.md "Go to Mathf Component in the Manual")

## Declaration

```csharp
public static float Cos(float f);
```

### Parameters

| Parameter | Description |
| --- | --- |
| f | The input angle, in radians. |

### Returns

**float**
The return value between -1 and +1.

### Description

Returns the cosine for the input angle `f`.

**Note:** If using very large numbers with this function, there is an acceptable range for input angle values for this method, beyond which the calculation will fail. On windows, the acceptable range is approximately between -9223372036854775295 to 9223372036854775295. This range may differ on other platforms. For values outside of the acceptable range, the Cos method returns the input value, rather than throwing an exception.  
  
Additional resources: [Sin](Mathf.Sin.md), [Tan](Mathf.Tan.md).

```csharp
using UnityEngine;
using System.Collections;

public class PolyDrawExample : MonoBehaviour
{
    public int numberOfSides;
    public float polygonRadius;
    public Vector2 polygonCenter;

    void Update()
    {
        DebugDrawPolygon(polygonCenter, polygonRadius, numberOfSides);
    }

    // Draw a polygon in the XY plane with a specfied position, number of sides
    // and radius.
    void DebugDrawPolygon(Vector2 center, float radius, int numSides)
    {
        // The corner that is used to start the polygon (parallel to the X axis).
        Vector2 startCorner = new Vector2(radius, 0) + center;

        // The "previous" corner point, initialised to the starting corner.
        Vector2 previousCorner = startCorner;

        // For each corner after the starting corner...
        for (int i = 1; i < numSides; i++)
        {
            // Calculate the angle of the corner in radians.
            float cornerAngle = 2f * Mathf.PI / (float)numSides * i;

            // Get the X and Y coordinates of the corner point.
            Vector2 currentCorner = new Vector2(Mathf.Cos(cornerAngle) * radius, Mathf.Sin(cornerAngle) * radius) + center;

            // Draw a side of the polygon by connecting the current corner to the previous one.
            Debug.DrawLine(currentCorner, previousCorner);

            // Having used the current corner, it now becomes the previous corner.
            previousCorner = currentCorner;
        }

        // Draw the final side by connecting the last corner to the starting corner.
        Debug.DrawLine(startCorner, previousCorner);
    }
}
```
