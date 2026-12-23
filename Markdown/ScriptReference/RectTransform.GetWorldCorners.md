---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RectTransform.GetWorldCorners.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RectTransform.GetWorldCorners.html"
source_sha256: b4912905316aee5a7372e3249b69391e1bab90821b6c725384b56669f70a138e
---

# [RectTransform](RectTransform.md).GetWorldCorners

## Declaration

```csharp
public void GetWorldCorners(Vector3[] fourCornersArray);
```

### Parameters

| Parameter | Description |
| --- | --- |
| fourCornersArray | The array that corners are filled into. |

### Description

Get the corners of the calculated rectangle in world space.

Each corner provides its world space value. The returned array of
4 vertices is clockwise. It starts bottom left and rotates to top left,
then top right, and finally bottom right. Note that bottom left, for
example, is an (x, y, z) vector with x being left and y being bottom.  
  
**Note**: If the [RectTransform](RectTransform.md) is rotated in Z then the dimensions of the [GetWorldCorners](RectTransform.GetWorldCorners.md)
will be changed.

```csharp
using UnityEngine;

// GetWorldCorners():
//  Access the RectTransform and read the vertices
//  that define the location and size of the
//  object.

public class ExampleClass : MonoBehaviour
{
    RectTransform rt;

    void Start()
    {
        rt = GetComponent<RectTransform>();
        DisplayWorldCorners();
    }

    void DisplayWorldCorners()
    {
        Vector3[] v = new Vector3[4];
        rt.GetWorldCorners(v);

        Debug.Log("World Corners");
        for (var i = 0; i < 4; i++)
        {
            Debug.Log("World Corner " + i + " : " + v[i]);
        }
    }
}
```

Additional resources: [GetLocalCorners](RectTransform.GetLocalCorners.md).
