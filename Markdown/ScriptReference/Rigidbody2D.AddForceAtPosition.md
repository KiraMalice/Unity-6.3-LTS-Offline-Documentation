---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rigidbody2D.AddForceAtPosition.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rigidbody2D.AddForceAtPosition.html"
source_sha256: 4eefdb4dba16225e6e077a9cdf31973a5b688283c9ec1bc6350c36e89adb2d87
---

# [Rigidbody2D](Rigidbody2D.md).AddForceAtPosition

## Declaration

```csharp
public void AddForceAtPosition(Vector2 force,
Vector2 position,
ForceMode2D mode = ForceMode2D.Force);
```

### Parameters

| Parameter | Description |
| --- | --- |
| force | Components of the force in the X and Y axes. |
| position | Position in world space to apply the force. |
| mode | The method used to apply the specified force. |

### Description

Apply a force at a given position in space.

The [AddForce](Rigidbody2D.AddForce.md) function applies a force that acts straight through the rigidbody's centre of mass and so produces only positional movement and no rotation. *AddForceAtPosition* can apply the force at any position in world space and will typically also apply a *torque* to the object which will set it rotating. Note that for the purposes of this function, the rigidbody is just a coordinate space of infinite size, so there is no reason why the force needs to be applied within the confines of the object's graphic or colliders.  
  
Additional resources:: [AddForce](Rigidbody2D.AddForce.md), [AddTorque](Rigidbody2D.AddTorque.md), [AddForceAtPosition](Rigidbody2D.AddForceAtPosition.md), [ForceMode2D](ForceMode2D.md).
