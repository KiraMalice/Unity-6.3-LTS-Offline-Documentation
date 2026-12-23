---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rigidbody2D.AddForceY.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rigidbody2D.AddForceY.html"
source_sha256: e5b81740b313df2ebf88832e1ad776c6d912d6ffe9c52b5f12e80b01bab4a5d7
---

# [Rigidbody2D](Rigidbody2D.md).AddForceY

## Declaration

```csharp
public void AddForceY(float force,
ForceMode2D mode = ForceMode2D.Force);
```

### Parameters

| Parameter | Description |
| --- | --- |
| force | The force to add to the Y component of the Linear Velocity in the world space of the [Rigidbody2D](Rigidbody2D.md). |
| mode | The method used to apply the specified force. |

### Description

Adds a force to the Y component of the [Rigidbody2D.linearVelocity](Rigidbody2D-linearVelocity.md) only leaving the X component of the world space [Rigidbody2D.linearVelocity](Rigidbody2D-linearVelocity.md) untouched.

Additional resources: [Rigidbody2D.AddForceX](Rigidbody2D.AddForceX.md) and [Rigidbody2D.AddForce](Rigidbody2D.AddForce.md).
