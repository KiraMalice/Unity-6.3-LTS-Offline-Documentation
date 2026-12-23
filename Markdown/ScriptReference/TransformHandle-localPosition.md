---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TransformHandle-localPosition.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TransformHandle-localPosition.html"
source_sha256: 75241e892ea9781da972bfa48bd34a3023fdc0cf630c1f3875fe53acd5e5ef4d
---

# [TransformHandle](TransformHandle.md).localPosition

[Switch to Manual](../Manual/class-TransformHandle.md "Go to TransformHandle Component in the Manual")

## Declaration

```csharp
public Vector3 localPosition;
```

### Description

Position of the transform relative to the parent transform.

If the transform has no parent, it's the same as [TransformHandle.position](TransformHandle-position.md).  
  
Like most Transform operations, localPosition may not always be accessible, particularly during certain operations such as an [Undo](Undo.md) operation or before the transform hierarchy is fully initialized. For example, OnValidate() can be invoked before the hierarchy is completely set up, potentially causing a logged error. If you attempt to access localPosition at an incompatible time, it will return Vector3.zero instead of the actual value.

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    void Example()
    {
        // Move the object to the same position as the parent:
        TransformHandle thisTransformHandle = transformHandle;
        thisTransformHandle.localPosition = new Vector3(0, 0, 0);

        // Get the y component of the position relative to the parent
        // and print it to the Console
        print(transformHandle.localPosition.y);
    }
}
```

Note that the parent transform's world rotation and scale are applied to the local position when calculating the world position.
This means that while 1 unit in [TransformHandle.position](TransformHandle-position.md) is always 1 unit, 1 unit in [TransformHandle.localPosition](TransformHandle-localPosition.md) will get scaled by the scale of all ancestors.
