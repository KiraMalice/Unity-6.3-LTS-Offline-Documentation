---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rigidbody.MoveRotation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rigidbody.MoveRotation.html"
source_sha256: 736a68d7be70135a9a9718316944a2fae75accf508487f3872337885d0819ad5
---

# [Rigidbody](Rigidbody.md).MoveRotation

[Switch to Manual](../Manual/class-Rigidbody.md "Go to Rigidbody Component in the Manual")

## Declaration

```csharp
public void MoveRotation(Quaternion rotation);
```

### Parameters

| Parameter | Description |
| --- | --- |
| rotation | The new rotation for the Rigidbody. |

### Description

Rotates the rigidbody to `rotation`.

Use [Rigidbody.MoveRotation](Rigidbody.MoveRotation.md) to rotate a [Rigidbody](Rigidbody.md), complying with the Rigidbody's interpolation setting.  
  
If Rigidbody interpolation is enabled on the [Rigidbody](Rigidbody.md), calling [Rigidbody.MoveRotation](Rigidbody.MoveRotation.md) will resulting in a smooth transition between the two rotations in any intermediate frames rendered. This should be used if you want to continuously rotate a rigidbody in each [FixedUpdate](PlayerLoop.FixedUpdate.md).  
  
Set [Rigidbody.rotation](Rigidbody-rotation.md) instead, if you want to teleport a rigidbody from one rotation to another, with no intermediate positions being rendered.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    Rigidbody m_Rigidbody;
    Vector3 m_EulerAngleVelocity;

    void Start()
    {
        //Fetch the Rigidbody from the GameObject with this script attached
        m_Rigidbody = GetComponent<Rigidbody>();

        //Set the angular velocity of the Rigidbody (rotating around the Y axis, 100 deg/sec)
        m_EulerAngleVelocity = new Vector3(0, 100, 0);
    }

    void FixedUpdate()
    {
        Quaternion deltaRotation = Quaternion.Euler(m_EulerAngleVelocity * Time.fixedDeltaTime);
        m_Rigidbody.MoveRotation(m_Rigidbody.rotation * deltaRotation);
    }
}
```
