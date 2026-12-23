---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rigidbody2D.AddRelativeForceX.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rigidbody2D.AddRelativeForceX.html"
source_sha256: 06411b513d6c5d1ddb9214b14324c58a9055993ad9fda3067aeb83dff1d97c4f
---

# [Rigidbody2D](Rigidbody2D.md).AddRelativeForceX

## Declaration

```csharp
public void AddRelativeForceX(float force,
ForceMode2D mode = ForceMode2D.Force);
```

### Parameters

| Parameter | Description |
| --- | --- |
| force | The force to add to the X component of the Linear Velocity in the local space of the [Rigidbody2D](Rigidbody2D.md). |
| mode | The method used to apply the specified force. |

### Description

Adds a force to the X component of the [Rigidbody2D.linearVelocity](Rigidbody2D-linearVelocity.md) in the local space of the [Rigidbody2D](Rigidbody2D.md) only leaving the Y component of the local space [Rigidbody2D.linearVelocity](Rigidbody2D-linearVelocity.md) untouched.

Additional resources: [Rigidbody2D.AddRelativeForceY](Rigidbody2D.AddRelativeForceY.md) and [Rigidbody2D.AddRelativeForce](Rigidbody2D.AddRelativeForce.md).
