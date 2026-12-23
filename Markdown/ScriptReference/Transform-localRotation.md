---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Transform-localRotation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Transform-localRotation.html"
source_sha256: 69ddb69cb61048670b02b797c9852bf3640e6802c92babe9d5a5113fdc531e7a
---

# [Transform](Transform.md).localRotation

[Switch to Manual](../Manual/class-Transform.md "Go to Transform Component in the Manual")

## Declaration

```csharp
public Quaternion localRotation;
```

### Description

The rotation of the transform relative to the transform rotation of the parent.

Unity stores rotations as Quaternions internally. To rotate an object, use [Transform.Rotate](Transform.Rotate.md).
Use [Transform.localEulerAngles](Transform-localEulerAngles.md) for modifying the rotation as euler angles.

```csharp
using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    void Example()
    {
        transform.localRotation = Quaternion.identity;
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

        transform.localRotation = Quaternion.Euler(x, 0, z);
    }
}
```
