---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rigidbody-linearDamping.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rigidbody-linearDamping.html"
source_sha256: a85eee475fcc7a003cdee4b823e01a0131d5df66616261c0e8e033e5e81ac065
---

# [Rigidbody](Rigidbody.md).linearDamping

[Switch to Manual](../Manual/class-Rigidbody.md "Go to Rigidbody Component in the Manual")

## Declaration

```csharp
public float linearDamping;
```

### Description

The linear damping of the Rigidbody linear velocity.

linearDamping can be used to slow down an object.
Zero indicates that no damping should be used whereas higher values increase the damping, effectively slowing down the linear motion faster.
**Note:** The following formula is how the linear damping is applied: `linearVelocity *= ( 1 - linearDamping * dt )`
Additional resources: [Rigidbody.angularDamping](Rigidbody-angularDamping.md).

```csharp
using UnityEngine;
using UnityEngine.InputSystem;

public class ExampleClass : MonoBehaviour
{
    public Rigidbody rb;

    void Start()
    {
        rb = GetComponent<Rigidbody>();
    }

    void OpenParachute()
    {
        rb.linearDamping = 20;
    }

    void Update()
    {
        if (Keyboard.current.spaceKey.isPressed)
            OpenParachute();
    }
}
```
