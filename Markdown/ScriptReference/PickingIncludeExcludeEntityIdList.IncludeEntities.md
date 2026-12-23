---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PickingIncludeExcludeEntityIdList.IncludeEntities.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PickingIncludeExcludeEntityIdList.IncludeEntities.html"
source_sha256: 4e864c38a50b75028ebf7d1c82afae8cca443a39cd1a5b715dc1d6f4b54b1ca8
---

# [PickingIncludeExcludeEntityIdList](PickingIncludeExcludeEntityIdList.md).IncludeEntities

## Declaration

```csharp
public NativeArray<EntityId> IncludeEntities;
```

### Description

An array of DOTS Entity IDs that the picking algorithm exclusively considers when it selects the nearest object. If this is null, Unity considers all DOTS Entities in open scenes for selection.
