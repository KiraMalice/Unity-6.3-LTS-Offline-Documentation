---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PickingIncludeExcludeEntityIdList.IncludeRenderers.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PickingIncludeExcludeEntityIdList.IncludeRenderers.html"
source_sha256: c2232f9a72aea0ca90c9ac6dbe55810a5338fddf5dd4c9f97c8ec1b3e6000181
---

# [PickingIncludeExcludeEntityIdList](PickingIncludeExcludeEntityIdList.md).IncludeRenderers

## Declaration

```csharp
public NativeArray<EntityId> IncludeRenderers;
```

### Description

An array of GameObjects that the picking algorithm exclusively considers when it selects the nearest object. If this is null, Unity considers all GameObjects in open scenes for selection.
