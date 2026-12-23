---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rigidbody2D.AddRelativeForce.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rigidbody2D.AddRelativeForce.html"
source_sha256: f1ef17a31fdb0f82de931efba2a45ba6bb49e19556ef6a2119ce72f3544c5f96
---

# [Rigidbody2D](Rigidbody2D.md).AddRelativeForce

## Declaration

```csharp
public void AddRelativeForce(Vector2 relativeForce,
ForceMode2D mode = ForceMode2D.Force);
```

### Parameters

| Parameter | Description |
| --- | --- |
| relativeForce | Components of the force in the X and Y axes. |
| mode | The method used to apply the specified force. |

### Description

Adds a force to the local space [Rigidbody2D.linearVelocity](Rigidbody2D-linearVelocity.md). In other words, the force is applied in the rotated coordinate space of the [Rigidbody2D](Rigidbody2D.md).

Additional resources: [Rigidbody2D.AddForce](Rigidbody2D.AddForce.md), [Rigidbody2D.AddForceAtPosition](Rigidbody2D.AddForceAtPosition.md) and [Rigidbody2D.AddTorque](Rigidbody2D.AddTorque.md).
