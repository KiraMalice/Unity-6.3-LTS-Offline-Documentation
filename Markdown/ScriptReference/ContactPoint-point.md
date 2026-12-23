---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ContactPoint-point.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ContactPoint-point.html"
source_sha256: b6cd9c8319de497023a6f905eab71b531062ef0bbaa7fe0e0ee1f2f592e6c12a
---

# [ContactPoint](ContactPoint.md).point

## Declaration

```csharp
public Vector3 point;
```

### Description

The point of contact.

The point of contact in world space where the collision contact occurred.
This represents the point on the surface of the collider where the contact was detected. The value is expressed in world space, meaning it is relative to the global coordinate system of the scene, not the local space of either colliding object.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    // Print how many points are colliding this transform
    // And print the first point that is colliding.
    void OnCollisionEnter(Collision other)
    {
        print("Points colliding: " + other.contacts.Length);
        print("First point that collided: " + other.contacts[0].point);
    }
}
```
