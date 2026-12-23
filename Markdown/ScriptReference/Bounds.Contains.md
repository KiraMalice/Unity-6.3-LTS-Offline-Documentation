---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Bounds.Contains.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Bounds.Contains.html"
source_sha256: ce98ff853219cf61c080a714cb99d2087438e4cdce58f3011d99f6db57dfd315
---

# [Bounds](Bounds.md).Contains

## Declaration

```csharp
public bool Contains(Vector3 point);
```

### Description

Is `point` contained in the bounding box?

If the `point` passed into [Contains](Bounds.Contains.md) is inside the bounding box
a value of True is returned. Points on the min and max limits (corners and edges) of the bounding box are considered inside.  
  
**Note:** If [Bounds.extents](Bounds-extents.md) contains a negative value in any coordinate then
[Bounds.Contains](Bounds.Contains.md) will always return False.

```csharp
//Attach this script to a GameObject with a Collider component
//Create an empty GameObject (Create>Create Empty) and attach it in the New Transform field in the Inspector of the first GameObject
//This script tells if a point  you specify (the position of the empty GameObject) is within the first GameObject’s Collider

using UnityEngine;

public class Example : MonoBehaviour
{
    //Make sure to assign this in the Inspector window
    public Transform m_NewTransform;
    Collider m_Collider;
    Vector3 m_Point;

    void Start()
    {
        //Fetch the Collider from the GameObject this script is attached to
        m_Collider = GetComponent<Collider>();
        //Assign the point to be that of the Transform you assign in the Inspector window
        m_Point = m_NewTransform.position;
    }

    void Update()
    {
        //If the first GameObject's Bounds contains the Transform's position, output a message in the console
        if (m_Collider.bounds.Contains(m_Point))
        {
            Debug.Log("Bounds contain the point : " + m_Point);
        }
    }
}
```
