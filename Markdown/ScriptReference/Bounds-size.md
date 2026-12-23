---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Bounds-size.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Bounds-size.html"
source_sha256: f43fc3cbfe13e160901f31396214f447c201c47fa825c245049434659f85bbdf
---

# [Bounds](Bounds.md).size

## Declaration

```csharp
public Vector3 size;
```

### Description

The total size of the box. This is always twice as large as the [extents](Bounds-extents.md).

*size.x* is the width, *size.y* is the height and *size.z* is the depth of the box. Note that *size* is given in world size. A Bound surrounding a tall human might have *size.y* approximately 2.0f, meaning a 2 meter height body.

```csharp
//This script outputs the size of the Collider bounds to the console

using UnityEngine;

public class Example : MonoBehaviour
{
    Collider m_Collider;
    Vector3 m_Size;

    void Start()
    {
        //Fetch the Collider from the GameObject
        m_Collider = GetComponent<Collider>();

        //Fetch the size of the Collider volume
        m_Size = m_Collider.bounds.size;

        //Output to the console the size of the Collider volume
        Debug.Log("Collider Size : " + m_Size);
    }
}
```
