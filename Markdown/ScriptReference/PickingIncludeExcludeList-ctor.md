---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PickingIncludeExcludeList-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PickingIncludeExcludeList-ctor.html"
source_sha256: 685b325ced49087032e54757287d85747ea63d0a32bffbe74d6f4cb3e12f0aa5
---

**Method group is Obsolete**

# PickingIncludeExcludeList Constructor

## Declaration

```csharp
Obsolete 


public PickingIncludeExcludeList(List<int> includeRendererInstanceIDs,
List<int> excludeRendererInstanceIDs,
List<int> includeEntityIndices,
List<int> excludeEntityIndices,
Unity.Collections.Allocator allocator);
```

### Parameters

| Parameter | Description |
| --- | --- |
| includeRendererInstanceIDs | UnityEngine.Renderer instanceIDs to be included. |
| excludeRendererInstanceIDs | UnityEngine.Renderer instanceIDs to be excluded. |
| includeEntityIndices | DOTS Entity indices to be included. |
| excludeEntityIndices | DOTS Entity indices to be excluded. |
| allocator | Allocator to use to construct the four Unity.Collections.NativeArray of the PickingIncludeExcludeList. |

### Description

Construct a PickingIncludeExcludeList.
