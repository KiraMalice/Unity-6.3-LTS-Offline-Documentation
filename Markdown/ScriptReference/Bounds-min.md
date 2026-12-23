---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Bounds-min.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Bounds-min.html"
source_sha256: bc2974edec0686346d782c9e97f88dcd7cbf5558caf63faa4464fe521b25a86c
---

# [Bounds](Bounds.md).min

## Declaration

```csharp
public Vector3 min;
```

### Description

The minimal point of the box. This is always equal to *center-extents*.

```csharp
using UnityEngine;

public class ColliderBounds : MonoBehaviour
{
    Collider m_Collider;
    Vector3 m_Center;
    Vector3 m_Size, m_Min, m_Max;

    void Start()
    {
        //Fetch the Collider from the GameObject
        m_Collider = GetComponent<Collider>();
        //Fetch the center of the Collider volume
        m_Center = m_Collider.bounds.center;
        //Fetch the size of the Collider volume
        m_Size = m_Collider.bounds.size;
        //Fetch the minimum and maximum bounds of the Collider volume
        m_Min = m_Collider.bounds.min;
        m_Max = m_Collider.bounds.max;
        //Output this data into the console
        OutputData();
    }

    void OutputData()
    {
        //Output to the console the center and size of the Collider volume
        Debug.Log("Collider Center : " + m_Center);
        Debug.Log("Collider Size : " + m_Size);
        Debug.Log("Collider bound Minimum : " + m_Min);
        Debug.Log("Collider bound Maximum : " + m_Max);
    }
}
```
