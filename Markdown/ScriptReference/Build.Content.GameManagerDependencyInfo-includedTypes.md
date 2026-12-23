---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Build.Content.GameManagerDependencyInfo-includedTypes.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Build.Content.GameManagerDependencyInfo-includedTypes.html"
source_sha256: 2bb61e09c9392a8847e2808334b794409b039ecf8409449191ffcffe506c3569
---

# [GameManagerDependencyInfo](Build.Content.GameManagerDependencyInfo.md).includedTypes

## Declaration

```csharp
public ReadOnlyCollection<Type> includedTypes;
```

### Description

The project-wide identifiers for the game manager classes referenced in this collection of dependency information.

Note: the elements of the [managerObjects](Build.Content.GameManagerDependencyInfo-managerObjects.md) and [includedTypes](Build.Content.GameManagerDependencyInfo-includedTypes.md) lists correspond to each other. An element at a given index in one list corresponds to the same manager class as the element at the same index in the other.
