---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rigidbody.ClosestPointOnBounds.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rigidbody.ClosestPointOnBounds.html"
source_sha256: eca528f0694be3eb53733f7638e82cf270b44d3dba7608a0f14fed49d4a21c84
---

# [Rigidbody](Rigidbody.md).ClosestPointOnBounds

[Switch to Manual](../Manual/class-Rigidbody.md "Go to Rigidbody Component in the Manual")

## Declaration

```csharp
public Vector3 ClosestPointOnBounds(Vector3 position);
```

### Description

The closest point to the bounding box of the attached colliders.

```csharp
// Subtract damage from a character's hit points when an
// explosion occurs.

using UnityEngine;
using System.Collections;

public class ExampleClass : MonoBehaviour
{
    public float hitPoints = 10.0F;
    public Rigidbody rb;

    void Start()
    {
        rb = GetComponent<Rigidbody>();
    }

    void ApplyDamage(Vector3 explosionPos, float radius)
    {
        Vector3 closestPoint = rb.ClosestPointOnBounds(explosionPos);
        float distance = Vector3.Distance(closestPoint, explosionPos);
        float damage = 1.0F - Mathf.Clamp01(distance / radius);
        damage *= 10;
        hitPoints -= damage;
    }
}
```
