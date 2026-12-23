---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsShape-startStaticContacts.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsShape-startStaticContacts.html"
source_sha256: 7ac3ba45f8576786d8685b2fab1d1f3d7bbae96677021c696761e1f076cc9978
---

# [PhysicsShape](LowLevelPhysics2D.PhysicsShape.md).startStaticContacts

## Declaration

```csharp
public bool startStaticContacts;
```

### Description

Normally shapes on Static bodies don't create contacts when they are added to the world.
This overrides that behavior and causes contact creation.
This significantly slows down Static body creation which can be important when there are many Static shapes.
This is implicitly always true for Triggers, Dynamic bodies and Kinematic bodies.  
  
 See [PhysicsShapeDefinition.startStaticContacts](LowLevelPhysics2D.PhysicsShapeDefinition-startStaticContacts.md).
