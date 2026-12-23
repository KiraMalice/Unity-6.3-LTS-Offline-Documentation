---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rigidbody2D-totalForce.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rigidbody2D-totalForce.html"
source_sha256: 1485685236f1ddd30d0452ff5fa917ab2a48d1dc041bec8b3c892086fafd5d0d
---

# [Rigidbody2D](Rigidbody2D.md).totalForce

## Declaration

```csharp
public Vector2 totalForce;
```

### Description

The total amount of force that has been explicitly applied to this [Rigidbody2D](Rigidbody2D.md) since the last physics simulation step.

When adding force to the [Rigidbody2D](Rigidbody2D.md) using [Rigidbody2D.AddForce](Rigidbody2D.AddForce.md), [Rigidbody2D.AddForceAtPosition](Rigidbody2D.AddForceAtPosition.md) or [Rigidbody2D.AddRelativeForce](Rigidbody2D.AddRelativeForce.md) the force total is summed. This only applies when using [ForceMode2D.Force](ForceMode2D.Force.md) and not when using [ForceMode2D.Impulse](ForceMode2D.Impulse.md).  
  
During the next simulation step, the total force will be time-integrated into the [Rigidbody2D.linearVelocity](Rigidbody2D-linearVelocity.md) then automatically reset to [zero](Vector2-zero.md).  
  
**NOTE**: Only a [Rigidbody2D](Rigidbody2D.md) with a [Dynamic Body Type](RigidbodyType2D.Dynamic.md) will respond to force or torque. Setting this property on a [Kinematic Body Type](RigidbodyType2D.Kinematic.md) or [Static Body Type](RigidbodyType2D.Static.md) will have no effect.

```csharp
using UnityEngine;
using UnityEngine.Assertions;

public class Example : MonoBehaviour
{
    void Start()
    {
        // Fetch the rigidbody.
        var body = GetComponent<Rigidbody2D>();

        // Make the assumption the body has no previous force applied.
        Assert.AreEqual(Vector2.zero, body.totalForce);

        // Initialize a force.
        var force = new Vector2(3f, 2f);

        // Add the force.
        body.AddForce(force);

        // The total force should be what we just added.
        Assert.AreEqual(force, body.totalForce);

        // Add the same force again.
        body.AddForce(force);

        // The total force should still be what we've added.
        Assert.AreEqual(force * 2f, body.totalForce);

        // We can reset any force that has been applied since the last simulation step.
        body.totalForce = Vector2.zero;
    }
}
```
