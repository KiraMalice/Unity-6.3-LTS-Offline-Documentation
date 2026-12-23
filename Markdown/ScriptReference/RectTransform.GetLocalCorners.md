---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RectTransform.GetLocalCorners.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RectTransform.GetLocalCorners.html"
source_sha256: 6f310c049f51e9b6559cc7311ef1d51b039a7b7577c476e5a6c31198700caab0
---

# [RectTransform](RectTransform.md).GetLocalCorners

## Declaration

```csharp
public void GetLocalCorners(Vector3[] fourCornersArray);
```

### Parameters

| Parameter | Description |
| --- | --- |
| fourCornersArray | The array that corners are filled into. |

### Description

Get the corners of the calculated rectangle in the local space of its Transform.

Each corner provides its local space value. The returned array of
4 vertices is clockwise. It starts bottom left and rotates to top left,
then top right, and finally bottom right. Note that bottom left, for
example, is an (x, y, z) vector with x being left and y being bottom.  
  
**Note**: If the [RectTransform](RectTransform.md) is rotated in Z then the dimensions of the [GetLocalCorners](RectTransform.GetLocalCorners.md)
will not be changed.  
  
Additional resources: [GetWorldCorners](RectTransform.GetWorldCorners.md).

```csharp
using UnityEngine;

// GetLocalCorners():
//   Rotate the local corners and display
//   the corner values.

public class ExampleClass : MonoBehaviour
{
    RectTransform rt;

    void Start()
    {
        rt = GetComponent<RectTransform>();
        DisplayLocalCorners();
    }

    void DisplayLocalCorners()
    {
        Vector3[] v = new Vector3[4];

        rt.rotation = Quaternion.AngleAxis(45, Vector3.forward);
        rt.GetLocalCorners(v);

        Debug.Log("Local Corners");
        for (var i = 0; i < 4; i++)
        {
            Debug.Log("Local Corner " + i + " : " + v[i]);
        }
    }
}
```

Additional resources: [GetWorldCorners](RectTransform.GetWorldCorners.md).
