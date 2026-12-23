---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ContactPoint2D-separation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ContactPoint2D-separation.html"
source_sha256: cfe4dbb88b569a73363fff5d19177485da69a13681d9bcc47495c6c168ec0405
---

# [ContactPoint2D](ContactPoint2D.md).separation

## Declaration

```csharp
public float separation;
```

### Description

Gets the distance between the colliders at the contact point.

Unity's physics engine tracks the distances between all potentially overlapping colliders. Once a given collider pair has overlapped (collided), contacts are immediately generated and an OnCollisionEnter2D event is sent. While the collider pair is still active, the distance between the colliders can be greater than zero, equal to zero, or even less than zero when the colliders are still apart, touching, or overlapping respectively.
