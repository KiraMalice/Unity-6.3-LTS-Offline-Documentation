---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Build.Content.GameManagerDependencyInfo-managerObjects.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Build.Content.GameManagerDependencyInfo-managerObjects.html"
source_sha256: 365a1861850458f57d93ec4e29f21aba96dab12875c586271fd7db1967dedea8
---

# [GameManagerDependencyInfo](Build.Content.GameManagerDependencyInfo.md).managerObjects

## Declaration

```csharp
public ReadOnlyCollection<ObjectIdentifier> managerObjects;
```

### Description

The project-wide identifiers for the game manager classes referenced in this collection of dependency information.

Note: the elements of the [managerObjects](Build.Content.GameManagerDependencyInfo-managerObjects.md) and [includedTypes](Build.Content.GameManagerDependencyInfo-includedTypes.md) lists correspond to each other. An element at a given index in one list corresponds to the same manager class as the element at the same index in the other.
