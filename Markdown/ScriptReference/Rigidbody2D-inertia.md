---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rigidbody2D-inertia.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rigidbody2D-inertia.html"
source_sha256: 14ac83e67f3109bafea791fb66453d86e445cae1a88bb86a22a0996d39466a97
---

# [Rigidbody2D](Rigidbody2D.md).inertia

## Declaration

```csharp
public float inertia;
```

### Description

The Rigidbody's resistance to changes in angular velocity (rotation).

Rotational inertia controls a Rigidbody's resistance to changes in [angularVelocity](Rigidbody2D-angularVelocity.md). It is similar to how [mass](Rigidbody2D-mass.md) controls a Rigidbody's resistance to changes in [linearVelocity](Rigidbody2D-linearVelocity.md).  
  
The rotational inertia is automatically calculated based on the Rigidbody's [mass](Rigidbody2D-mass.md) position relative to the [centerOfMass](Rigidbody2D-centerOfMass.md). It can also be specified explicitly by setting this property in the same way [mass](Rigidbody2D-mass.md) can be set.
