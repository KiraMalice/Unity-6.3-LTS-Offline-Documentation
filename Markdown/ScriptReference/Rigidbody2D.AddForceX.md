---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rigidbody2D.AddForceX.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rigidbody2D.AddForceX.html"
source_sha256: 78914b5d0eafc509fe0f570047388aefbee691c301523e0cdc70ad3a161fea92
---

# [Rigidbody2D](Rigidbody2D.md).AddForceX

## Declaration

```csharp
public void AddForceX(float force,
ForceMode2D mode = ForceMode2D.Force);
```

### Parameters

| Parameter | Description |
| --- | --- |
| force | The force to add to the X component of the Linear Velocity in the world space of the [Rigidbody2D](Rigidbody2D.md). |
| mode | The method used to apply the specified force. |

### Description

Adds a force to the X component of the [Rigidbody2D.linearVelocity](Rigidbody2D-linearVelocity.md) only leaving the Y component of the world space [Rigidbody2D.linearVelocity](Rigidbody2D-linearVelocity.md) untouched.

Additional resources: [Rigidbody2D.AddForceY](Rigidbody2D.AddForceY.md) and [Rigidbody2D.AddForce](Rigidbody2D.AddForce.md).
