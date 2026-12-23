---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TransformHandle.TransformPoint.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TransformHandle.TransformPoint.html"
source_sha256: 5b36160e87ef0b2fb887c022f2efe23aca4dd061a1981a22ff5016007f882c43
---

# [TransformHandle](TransformHandle.md).TransformPoint

[Switch to Manual](../Manual/class-TransformHandle.md "Go to TransformHandle Component in the Manual")

## Declaration

```csharp
public Vector3 TransformPoint(Vector3 point);
```

### Description

Transforms `position` from local space to world space.

Note that the returned position is affected by scale. Use [TransformHandle.TransformDirection](TransformHandle.TransformDirection.md) if you are dealing with direction vectors.  
  
You can perform the opposite conversion, from world to local space using [TransformHandle.InverseTransformPoint](TransformHandle.InverseTransformPoint.md).  
  
If you need to transform many points at once consider using [TransformHandle.TransformPoints](TransformHandle.TransformPoints.md) instead as it is much faster than repeatedly calling this function.  
  
Additional resources: [TransformHandle.TransformPoints](TransformHandle.TransformPoints.md), [TransformHandle.TransformDirection](TransformHandle.TransformDirection.md), [TransformHandle.TransformVector](TransformHandle.TransformVector.md).

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    public GameObject someObject;
    public Vector3 thePosition;

    void Start()
    {
        // Instantiate an object to the right of the current object
        thePosition = transformHandle.TransformPoint(Vector3.right * 2);
        Instantiate(someObject, thePosition, someObject.transformHandle.rotation);
    }
}
```

---

## Declaration

```csharp
public Vector3 TransformPoint(float x,
float y,
float z);
```

### Description

Transforms the position `x`, `y`, `z` from local space to world space.

Note that the returned position is affected by scale. Use [TransformHandle.TransformDirection](TransformHandle.TransformDirection.md) if you are dealing with direction vectors.  
  
You can perform the opposite conversion, from world to local space using [TransformHandle.InverseTransformPoint](TransformHandle.InverseTransformPoint.md).  
  
If you need to transform many points at once consider using [TransformHandle.TransformPoints](TransformHandle.TransformPoints.md) instead as it is much faster than repeatedly calling this function.  
  
Additional resources: [TransformHandle.TransformPoints](TransformHandle.TransformPoints.md), [TransformHandle.TransformDirection](TransformHandle.TransformDirection.md), [TransformHandle.TransformVector](TransformHandle.TransformVector.md).

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    public GameObject someObject;

    void Start()
    {
        // Instantiate an object to the right of the current object
        Vector3 thePosition = transformHandle.TransformPoint(2, 0, 0);
        Instantiate(someObject, thePosition, someObject.transformHandle.rotation);
    }
}
```
