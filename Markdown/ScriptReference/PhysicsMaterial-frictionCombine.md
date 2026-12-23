---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PhysicsMaterial-frictionCombine.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PhysicsMaterial-frictionCombine.html"
source_sha256: 0f73d3042b875c4de7c798005b537470b1686260ceb3b54abfb24658bafacd06
---

# [PhysicsMaterial](PhysicsMaterial.md).frictionCombine

[Switch to Manual](../Manual/class-PhysicsMaterial.md "Go to PhysicsMaterial Component in the Manual")

## Declaration

```csharp
public PhysicsMaterialCombine frictionCombine;
```

### Description

Determines how the friction is combined.

Traditionally friction properties are dependent on the combination of the two materials in contact.
This is however impractical in a game. Instead you can use the combine mode to tune how the friction values of two materials are combined.
