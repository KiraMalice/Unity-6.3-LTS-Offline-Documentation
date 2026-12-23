---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ContactPoint-normal.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ContactPoint-normal.html"
source_sha256: fa793df5811533df38ee79a94f078716ca2649560fc820fa94a353b59252d8ef
---

# [ContactPoint](ContactPoint.md).normal

## Declaration

```csharp
public Vector3 normal;
```

### Description

Normal of the contact point.

The following example will draw a line to represent every normal from a collision. Each line will be drawn in the Scene view.

```csharp
using UnityEngine;

public class Example : MonoBehaviour
{
    void OnCollisionEnter(Collision other)
    {
        // Print how many points are colliding with this transform
        Debug.Log("Points colliding: " + other.contacts.Length);

        // Print the normal of the first point in the collision.
        Debug.Log("Normal of the first point: " + other.contacts[0].normal);

        // Draw a different colored ray for every normal in the collision
        foreach (var item in other.contacts)
        {
            Debug.DrawRay(item.point, item.normal * 100, Random.ColorHSV(0f, 1f, 1f, 1f, 0.5f, 1f), 10f);
        }
    }
}
```
