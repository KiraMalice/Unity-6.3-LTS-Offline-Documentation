---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Collider2D-layerOverridePriority.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Collider2D-layerOverridePriority.html"
source_sha256: 80d18b937e9c1375e7c6e6a20fc9691b6b99fe7a0d860fdee1580d6df73e5119
---

# [Collider2D](Collider2D.md).layerOverridePriority

## Declaration

```csharp
public int layerOverridePriority;
```

### Description

A decision priority assigned to this [Collider2D](Collider2D.md) used when there is a conflicting decision on whether a contact between itself and another [Collision2D](Collision2D.md) should happen or not.

The Layer Collision Matrix defines which Layers can and cannot contact other Layers. Addition Layer includes and excludes can be made per [Collider2D](Collider2D.md) or all [Collider2D](Collider2D.md) attached to a specific [Rigidbody2D](Rigidbody2D.md). Any contact involves two different [Collider2D](Collider2D.md) instances. Unfortunately this can result in one [Collider2D](Collider2D.md) deciding that it should contact the other [Collider2D](Collider2D.md) but the other [Collider2D](Collider2D.md) deciding it should not. There are rules however in determining and ultimately arbitrating the final decision on whether a contact should be created or not.  
  
The rules for a making a decision for contact between two [Collider2D](Collider2D.md), referred to here as A and B, are made in the following order:

1. If both A and B make the same decision then use that decision.
2. If only A or B are using a Layer include or exclude then use the decision for A or B that has include or exclude specified.
3. If both A and B are using a Layer include or exclude then use the decision from A or B that has the higher [Collider2D.layerOverridePriority](Collider2D-layerOverridePriority.md).
4. If A and B have the same [Collider2D.layerOverridePriority](Collider2D-layerOverridePriority.md) then the decision will be to not create a contact.

Additional resources: [Collider2D.includeLayers](Collider2D-includeLayers.md), [Collider2D.excludeLayers](Collider2D-excludeLayers.md), [Rigidbody2D.includeLayers](Rigidbody2D-includeLayers.md) & [Rigidbody2D.excludeLayers](Rigidbody2D-excludeLayers.md).
