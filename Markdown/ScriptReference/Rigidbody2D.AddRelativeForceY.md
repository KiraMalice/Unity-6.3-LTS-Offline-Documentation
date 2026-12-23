---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rigidbody2D.AddRelativeForceY.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rigidbody2D.AddRelativeForceY.html"
source_sha256: 9761ec1848fa16a57b43c7feab754d087664edb85bdca9f9f337532fe46c296e
---

# [Rigidbody2D](Rigidbody2D.md).AddRelativeForceY

## Declaration

```csharp
public void AddRelativeForceY(float force,
ForceMode2D mode = ForceMode2D.Force);
```

### Parameters

| Parameter | Description |
| --- | --- |
| force | The force to add to the Y component of the Linear Velocity in the local space of the [Rigidbody2D](Rigidbody2D.md). |
| mode | The method used to apply the specified force. |

### Description

Adds a force to the Y component of the [Rigidbody2D.linearVelocity](Rigidbody2D-linearVelocity.md) in the local space of the [Rigidbody2D](Rigidbody2D.md) only leaving the X component of the local space [Rigidbody2D.linearVelocity](Rigidbody2D-linearVelocity.md) untouched.

Additional resources: [Rigidbody2D.AddRelativeForceX](Rigidbody2D.AddRelativeForceX.md) and [Rigidbody2D.AddRelativeForce](Rigidbody2D.AddRelativeForce.md).
