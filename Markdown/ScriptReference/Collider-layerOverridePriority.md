---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Collider-layerOverridePriority.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Collider-layerOverridePriority.html"
source_sha256: c341eccbc53f33e91582616057cb30c50c220e2ab408c825900d52002c4745af
---

# [Collider](Collider.md).layerOverridePriority

## Declaration

```csharp
public int layerOverridePriority;
```

### Description

A decision priority assigned to this [Collider](Collider.md) used when there is a conflicting decision on whether a [Collider](Collider.md) can contact another [Collider](Collider.md).

The Layer Collision Matrix defines which layers can contact other layers. Additionally, you can include and exclude layers per [Collider](Collider.md) or for all [Collider](Collider.md)s attached to a specific [Rigidbody](Rigidbody.md) or [ArticulationBody](ArticulationBody.md). Any contact involves two different [Collider](Collider.md) instances. Unfortunately this can result in one [Collider](Collider.md) deciding that it should contact the other [Collider](Collider.md), but the other [Collider](Collider.md) deciding it shouldn't. There are rules to decide how these situations are handled.  
  
The rules for making a decision between two [Collider](Collider.md)s, referred to here as A and B, are made in the following order:

1. If both A and B make the same decision then use that decision.
2. If only A or B are using a layer include or exclude override, then use the decision for A or B that has the include or exclude override specified.
3. If both A and B are using a layer include or exclude override, then use the decision from A or B that has the higher [Collider.layerOverridePriority](Collider-layerOverridePriority.md).
4. If A and B have the same [Collider.layerOverridePriority](Collider-layerOverridePriority.md), then the decision will be to not create a contact.

Additional resources: [Collider.includeLayers](Collider-includeLayers.md), [Collider.excludeLayers](Collider-excludeLayers.md), [Rigidbody.includeLayers](Rigidbody-includeLayers.md), [Rigidbody.excludeLayers](Rigidbody-excludeLayers.md), [ArticulationBody.includeLayers](ArticulationBody-includeLayers.md), [ArticulationBody.excludeLayers](ArticulationBody-excludeLayers.md).
