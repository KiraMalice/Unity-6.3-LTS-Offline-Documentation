---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/TransformHandle-up.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/TransformHandle-up.html"
source_sha256: 911c45d6e41528f4f39adff568d715ccd15297ec75b177c659522c42039b92d3
---

# [TransformHandle](TransformHandle.md).up

[Switch to Manual](../Manual/class-TransformHandle.md "Go to TransformHandle Component in the Manual")

## Declaration

```csharp
public Vector3 up;
```

### Description

The green axis of the transform in world space.

Manipulate a GameObject’s position on the Y axis (green axis) of the transform in world space. Unlike [Vector3.up](Vector3-up.md), [TransformHandle.up](TransformHandle-up.md) moves the GameObject while also considering its rotation.  
  
When a GameObject is rotated, the green arrow representing the Y axis of the GameObject also changes direction. [TransformHandle.up](TransformHandle-up.md) moves the GameObject in the green arrow’s axis (Y).  
  
For moving the GameObject on the Y axis while ignoring rotation, see [Vector3.up](Vector3-up.md).

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    Rigidbody2D m_Rigidbody;
    float m_Speed;

    void Start()
    {
        //Fetch the Rigidbody component you attach from your GameObject
        m_Rigidbody = GetComponent<Rigidbody2D>();
        //Set the speed of the GameObject
        m_Speed = 10.0f;
    }

    void Update()
    {
        if (Input.GetKey(KeyCode.UpArrow))
        {
            //Move the Rigidbody upwards constantly at speed you define (the green arrow axis in Scene view)
            m_Rigidbody.linearVelocity = transformHandle.up * m_Speed;
        }

        if (Input.GetKey(KeyCode.DownArrow))
        {
            //Move the Rigidbody downwards constantly at the speed you define (the green arrow axis in Scene view)
            m_Rigidbody.linearVelocity = -transformHandle.up * m_Speed;
        }

        if (Input.GetKey(KeyCode.LeftArrow))
        {
            //rotate the sprite about the Z axis in the positive direction
            transformHandle.Rotate(new Vector3(0, 0, 1) * Time.deltaTime * m_Speed, Space.World);
        }

        if (Input.GetKey(KeyCode.RightArrow))
        {
            //rotate the sprite about the Z axis in the negative direction
            transformHandle.Rotate(new Vector3(0, 0, -1) * Time.deltaTime * m_Speed, Space.World);
        }
    }
}
```
