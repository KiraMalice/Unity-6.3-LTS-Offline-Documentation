---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rigidbody2D-useFullKinematicContacts.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rigidbody2D-useFullKinematicContacts.html"
source_sha256: c310e4faa8efd8b6da3e8a195412172a66ae541bea62e8001142a541c5d357d6
---

# [Rigidbody2D](Rigidbody2D.md).useFullKinematicContacts

## Declaration

```csharp
public bool useFullKinematicContacts;
```

### Description

Should kinematic/kinematic and kinematic/static collisions be allowed?

By default, colliders attached to a pair of [Rigidbody2D](Rigidbody2D.md) that are either both set to be kinematic or kinematic and static will not collide with each other. Only [Rigidbody2D](Rigidbody2D.md) where one is kinematic and the other is dynamic will collide by default.  
  
This default behaviour happens when this property is set to false however, when set to true then kinematic [Rigidbody2D](Rigidbody2D.md) are allowed to collide with other kinematic or static [Rigidbody2D](Rigidbody2D.md). When this happens, collision callbacks will be produced when kinematic/kinematic or kinematic/static pairs collide although no actual collision response will happen. In other words, callbacks will happen but the [Rigidbody2D](Rigidbody2D.md) will allow colliders to overlap similar to the situation when a [Collider2D](Collider2D.md) is set to be a trigger.  
  
This can be a useful feature if detecting collisions is required with details of the contact points and collision normal but without the automatic collision response.  
  
This is only used when the [bodyType](Rigidbody2D-bodyType.md) is set to [RigidbodyType2D.Kinematic](RigidbodyType2D.Kinematic.md).  
  
Additional resources: [bodyType](Rigidbody2D-bodyType.md).
