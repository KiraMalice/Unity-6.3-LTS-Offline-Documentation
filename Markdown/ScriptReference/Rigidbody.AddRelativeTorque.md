---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rigidbody.AddRelativeTorque.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rigidbody.AddRelativeTorque.html"
source_sha256: 773302f426f259a506d3941c48ffa58e3613d8e7f4960129bfc139dca1dbc528
---

# [Rigidbody](Rigidbody.md).AddRelativeTorque

[Switch to Manual](../Manual/class-Rigidbody.md "Go to Rigidbody Component in the Manual")

## Declaration

```csharp
public void AddRelativeTorque(Vector3 torque,
ForceMode mode = ForceMode.Force);
```

### Parameters

| Parameter | Description |
| --- | --- |
| torque | Torque vector in local coordinates. |

### Description

Adds a torque to the rigidbody relative to its coordinate system.

Force can be applied only to an active rigidbody. If a GameObject is inactive, AddRelativeTorque has no effect.  
  
Wakes up the Rigidbody by default. If the torque size is zero then the Rigidbody will not be woken up.  
  
For more information on how ForceMode affects angular velocity, see [Rigidbody.AddTorque](Rigidbody.AddTorque.md).  
  
Additional resources: [AddTorque](Rigidbody.AddTorque.md), [AddRelativeForce](Rigidbody.AddRelativeForce.md).

```csharp
// Rotate an object around its Y (upward) axis in response to
// left/right controls.

using UnityEngine;
using UnityEngine.InputSystem;

public class ExampleClass : MonoBehaviour
{
    private float torque = 4;
    private Rigidbody rb;
                        
    void Awake()
    {
        rb = GetComponent<Rigidbody>();
    }
    
    void FixedUpdate()
    {
        float turnInput = Keyboard.current.spaceKey.isPressed ? 1f : 0f;

        rb.AddRelativeTorque(Vector3.up * torque * turnInput);
    }
}
```

---

## Declaration

```csharp
public void AddRelativeTorque(float x,
float y,
float z,
ForceMode mode = ForceMode.Force);
```

### Parameters

| Parameter | Description |
| --- | --- |
| x | Size of torque along the local x-axis. |
| y | Size of torque along the local y-axis. |
| z | Size of torque along the local z-axis. |

### Description

Adds a torque to the rigidbody relative to its coordinate system.

Force can be applied only to an active rigidbody. If a GameObject is inactive, AddRelativeTorque has no effect.  
  
Wakes up the Rigidbody by default. If the torque size is zero then the Rigidbody will not be woken up.
