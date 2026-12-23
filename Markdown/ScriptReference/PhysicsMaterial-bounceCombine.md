---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PhysicsMaterial-bounceCombine.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PhysicsMaterial-bounceCombine.html"
source_sha256: 118b365c504bf0bd4a3524aa10cb19e9115c5969ed70a320dd1357f904f980d6
---

# [PhysicsMaterial](PhysicsMaterial.md).bounceCombine

[Switch to Manual](../Manual/class-PhysicsMaterial.md "Go to PhysicsMaterial Component in the Manual")

## Declaration

```csharp
public PhysicsMaterialCombine bounceCombine;
```

### Description

Determines how the bounciness is combined.

Traditionally bounciness properties are dependent on the combination of the two materials in contact.
This is however impractical in a game. Instead you can use the combine mode to tune how the bounciness values of two materials are combined.
