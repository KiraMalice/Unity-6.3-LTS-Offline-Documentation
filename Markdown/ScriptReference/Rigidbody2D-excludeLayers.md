---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rigidbody2D-excludeLayers.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rigidbody2D-excludeLayers.html"
source_sha256: b8b670ad99096658d14dee98e43a65e99827f4d3d80b211f66f71167f8fe73d2
---

# [Rigidbody2D](Rigidbody2D.md).excludeLayers

## Declaration

```csharp
public LayerMask excludeLayers;
```

### Description

The additional Layers that all [Collider2D](Collider2D.md) attached to this [Rigidbody2D](Rigidbody2D.md) should exclude when deciding if a contact with another [Collider2D](Collider2D.md) should happen or not.

The Layer Collision Matrix defines which Layers can and cannot contact other Layers. This property allows you to exclude Layers that all [Collider2D](Collider2D.md) attached to this [Rigidbody2D](Rigidbody2D.md) should not contact.  
  
When excluding Layers, all Layers that should be included are first included before finally excluding Layers. In other words, both including and excluding a Layer results in the Layer always being excluded.  
  
**NOTE**: Because Layers can be included or excluded differently depending on the settings of each [Collider2D](Collider2D.md) instance, there is the potential for a conflicting decision for whether contact should happen or not when two [Collider2D](Collider2D.md) instances come into contact with each other. You can find the detailed rules for how Unity arbitrates this decision in the [Collider2D.layerOverridePriority](Collider2D-layerOverridePriority.md) documentation.  
  
Additional resources: [Rigidbody2D.includeLayers](Rigidbody2D-includeLayers.md), [Collider2D.includeLayers](Collider2D-includeLayers.md) & [Collider2D.excludeLayers](Collider2D-excludeLayers.md).
