---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.MeshWriteData.SetNextIndex.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.MeshWriteData.SetNextIndex.html"
source_sha256: 9d9c1a2aae356c5e47cc4a9b6cbb5b757a1b8671e73e8b0cd6b6699e1a3f4af2
---

# [MeshWriteData](UIElements.MeshWriteData.md).SetNextIndex

## Declaration

```csharp
public void SetNextIndex(ushort index);
```

### Parameters

| Parameter | Description |
| --- | --- |
| index | The value of the next index. |

### Description

Assigns the value of the next index of the allocated indices list.

Used to iteratively fill the values of the allocated indices via repeated calls to this function until all values have been provided. This way of filling index data is mutually exclusive with the use of SetAllIndices.
After each invocation to this function, the internal counter for the next index is automatically incremented.
When this method is called, it is not possible to use SetAllIndices to fill the indices.
The index values provided refer directly to the vertices allocated in the same [MeshWriteData](UIElements.MeshWriteData.md) object. Thus, an index of 0 means the first vertex and index 1 means the second vertex and so on.
  
  
Note that calling SetNextIndex fewer times than the allocated number of indices will leave the remaining indices with random values as [MeshGenerationContext.Allocate](UIElements.MeshGenerationContext.Allocate.md) does not initialize the returned data to 0 to avoid redundant work.
