---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PhysicsMaterial2D.GetCombinedValues.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PhysicsMaterial2D.GetCombinedValues.html"
source_sha256: f0c5db1ba2713195b887b41a8f8e5861a04dcce261695837258f339a424809bf
---

# [PhysicsMaterial2D](PhysicsMaterial2D.md).GetCombinedValues

## Declaration

```csharp
public static float GetCombinedValues(float valueA,
float valueB,
PhysicsMaterialCombine2D materialCombineA,
PhysicsMaterialCombine2D materialCombineB);
```

### Parameters

| Parameter | Description |
| --- | --- |
| valueA | Friction or bounciness value used by one [Collider2D](Collider2D.md). |
| valueB | Friction or bounciness value used by another [Collider2D](Collider2D.md). |
| materialCombineA | The combined mode used by one [Collider2D](Collider2D.md). |
| materialCombineB | The combined mode used by another [Collider2D](Collider2D.md). |

### Returns

**float**
The effective friction or bounciness value used in the collision response.

### Description

Calculates the effective value used when two [Collider2D](Collider2D.md) come into contact with their own [PhysicsMaterial2D](PhysicsMaterial2D.md).

You can use this method to determine the exact friction or bounciness value applied when two [Collider2D](Collider2D.md) come into contact.
