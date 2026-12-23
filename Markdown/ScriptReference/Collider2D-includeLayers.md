---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Collider2D-includeLayers.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Collider2D-includeLayers.html"
source_sha256: 5b97f72a2c3ee5c526a4ec7dc5a070ff4a7cc0aec58508dd3286fab5c0a6c6ae
---

# [Collider2D](Collider2D.md).includeLayers

## Declaration

```csharp
public LayerMask includeLayers;
```

### Description

The additional Layers that this [Collider2D](Collider2D.md) should include when deciding if a contact with another [Collider2D](Collider2D.md) should happen or not.

The Layer Collision Matrix defines which Layers can and cannot contact other Layers. This property allows you to specify additional Layers that this specific [Collider2D](Collider2D.md) instance can contact.  
  
**NOTE**: Because Layers can be included or excluded differently depending on the settings of each [Collider2D](Collider2D.md) instance, there is the potential for a conflicting decision for whether contact should happen or not when two [Collider2D](Collider2D.md) instances come into contact with each other. You can find the detailed rules for how Unity arbitrates this decision in the [Collider2D.layerOverridePriority](Collider2D-layerOverridePriority.md) documentation.  
  
Additional resources: [Collider2D.excludeLayers](Collider2D-excludeLayers.md), [Rigidbody2D.includeLayers](Rigidbody2D-includeLayers.md) & [Rigidbody2D.excludeLayers](Rigidbody2D-excludeLayers.md).
