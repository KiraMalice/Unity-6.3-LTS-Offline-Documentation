---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PrefabInstanceStatus.Disconnected.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PrefabInstanceStatus.Disconnected.html"
source_sha256: 0ba64242f25c6609bbbae09e751c1348487802d5db678b036660930f4990472f
---

**Method group is Obsolete**

# [PrefabInstanceStatus](PrefabInstanceStatus.md).Disconnected

## Declaration

```csharp
Obsolete
```

### Description

The Prefab instance is not connected to its Prefab Asset.

Disconnected Prefab instances do not receive updates from their Prefab Asset, and it’s not possible to determine which overrides exist on the instance compared to the asset. The instance can get reconnected by either applying or reverting the Prefab instance as a whole.
