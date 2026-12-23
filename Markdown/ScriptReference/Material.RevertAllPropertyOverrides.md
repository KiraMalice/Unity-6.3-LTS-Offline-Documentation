---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Material.RevertAllPropertyOverrides.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Material.RevertAllPropertyOverrides.html"
source_sha256: 087582fe8845b2528a02ac6d926afbccacf9e2753cc20684d8379102c6964f4d
---

# [Material](Material.md).RevertAllPropertyOverrides

[Switch to Manual](../Manual/class-Material.md "Go to Material Component in the Manual")

## Declaration

```csharp
public void RevertAllPropertyOverrides();
```

### Description

Removes all property overrides on this material.

After reverting all Property overrides, the material will be in the same state as it's direct parent. Note that this method is Editor-only.  
  
Additional resources: [Material.RevertPropertyOverride](Material.RevertPropertyOverride.md).
