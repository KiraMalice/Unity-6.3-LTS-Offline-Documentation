---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RigidbodyType2D.Dynamic.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RigidbodyType2D.Dynamic.html"
source_sha256: 4dc831985fdaedcd230e9da38cd2ec17d1af5247588c3bd21e5dce33a619d3d2
---

# [RigidbodyType2D](RigidbodyType2D.md).Dynamic

## Declaration

```csharp

```

### Description

Sets the [Rigidbody2D](Rigidbody2D.md) to have dynamic behaviour.

Dynamic behaviour causes the [Rigidbody2D](Rigidbody2D.md) to react to gravity and applied forces including contacts with other dynamic or [Kinematic](RigidbodyType2D.Kinematic.md) [Rigidbody2D](Rigidbody2D.md).  
  
This type of [Rigidbody2D](Rigidbody2D.md) should be moved using forces and never repositioned explicitly.  
  
A dynamic [Rigidbody2D](Rigidbody2D.md) will collide with all other [Rigidbody2D](Rigidbody2D.md) body types.  
  
When an attached [Collider2D](Collider2D.md) is set to trigger, it will always produce a trigger for any [Collider2D](Collider2D.md) attached to all other [Rigidbody2D](Rigidbody2D.md) body types.  
  
Additional resources: [Rigidbody2D.bodyType](Rigidbody2D-bodyType.md).
