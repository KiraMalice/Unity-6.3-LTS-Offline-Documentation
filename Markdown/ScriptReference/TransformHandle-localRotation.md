---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TransformHandle-localRotation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TransformHandle-localRotation.html"
source_sha256: 2823bd7874a664c498fffc20c7a49173cd9dfe58c62eb5f0ea9721cd519b8ef4
---

# [TransformHandle](TransformHandle.md).localRotation

[Switch to Manual](../Manual/class-TransformHandle.md "Go to TransformHandle Component in the Manual")

## Declaration

```csharp
public Quaternion localRotation;
```

### Description

The rotation of the transform relative to the transform rotation of the parent.

Unity stores rotations as Quaternions internally. To rotate an object, use [TransformHandle.Rotate](TransformHandle.Rotate.md).
Use [TransformHandle.localEulerAngles](TransformHandle-localEulerAngles.md) for modifying the rotation as euler angles.

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    void Example()
    {
        TransformHandle thisTransformHandle = transformHandle;
        thisTransformHandle.localRotation = Quaternion.identity;
    }
}
```

Another example:

```csharp
using System.Collections;
using System.Collections.Generic;
using UnityEngine;

// Rotate a cylinder around the x and z axes. Switch from one to the other
// when the rotation in the current axis reaches 360 degrees.

public class ExampleScript : MonoBehaviour
{
    private float x;
    private float z;
    private bool rotateX;
    private float rotationSpeed;

    void Start()
    {
        x = 0.0f;
        z = 0.0f;
        rotateX = true;
        rotationSpeed = 75.0f;
    }

    void FixedUpdate()
    {
        if (rotateX == true)
        {
            x += Time.deltaTime * rotationSpeed;

            if (x > 360.0f)
            {
                x = 0.0f;
                rotateX = false;
            }
        }
        else
        {
            z += Time.deltaTime * rotationSpeed;

            if (z > 360.0f)
            {
                z = 0.0f;
                rotateX = true;
            }
        }

        TransformHandle thisTransformHandle = transformHandle;
        thisTransformHandle.localRotation = Quaternion.Euler(x, 0, z);
    }
}
```
