---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PickingIncludeExcludeEntityIdList-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PickingIncludeExcludeEntityIdList-ctor.html"
source_sha256: 20e34219a5530af5c895e7beaef9ed4f0c350980f1842c439608b564cc2250e0
---

# PickingIncludeExcludeEntityIdList Constructor

## Declaration

```csharp
public PickingIncludeExcludeEntityIdList(List<EntityId> includeRendererEntityIds,
List<EntityId> excludeRendererEntityIds,
List<EntityId> includeEntityIndices,
List<EntityId> excludeEntityIndices,
Unity.Collections.Allocator allocator);
```

### Parameters

| Parameter | Description |
| --- | --- |
| includeRendererEntityIds | UnityEngine.Renderer EntityIds to be included. |
| excludeRendererEntityIds | UnityEngine.Renderer EntityIds to be excluded. |
| includeEntityIndices | DOTS Entity indices to be included. |
| excludeEntityIndices | DOTS Entity indices to be excluded. |
| allocator | Allocator to use to construct the four Unity.Collections.NativeArray of the [PickingIncludeExcludeEntityIdList](PickingIncludeExcludeEntityIdList.md). |

### Description

Construct a [PickingIncludeExcludeEntityIdList](PickingIncludeExcludeEntityIdList.md).
