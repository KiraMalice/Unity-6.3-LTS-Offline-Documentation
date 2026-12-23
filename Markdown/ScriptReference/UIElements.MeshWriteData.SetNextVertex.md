---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.MeshWriteData.SetNextVertex.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.MeshWriteData.SetNextVertex.html"
source_sha256: 91ca756243810593738f4b76394623ad8f05aaf88b8a897874ee13025a259876
---

# [MeshWriteData](UIElements.MeshWriteData.md).SetNextVertex

## Declaration

```csharp
public void SetNextVertex(UIElements.Vertex vertex);
```

### Parameters

| Parameter | Description |
| --- | --- |
| vertex | The value of the next vertex. |

### Description

Assigns the value of the next vertex of the allocated vertices list.

Used to iteratively fill the values of the allocated vertices via repeated calls to this function until all values have been provided. This way of filling vertex data is mutually exclusive with the use of SetAllVertices.
After each invocation to this function, the internal counter for the next vertex is automatically incremented.
When this method is called, it is not possible to use SetAllVertices to fill the vertices.  
  
 Note that calling SetNextVertex fewer times than the allocated number of vertices will leave the remaining vertices with random values as [MeshGenerationContext.Allocate](UIElements.MeshGenerationContext.Allocate.md) does not initialize the returned data to 0 to avoid redundant work.
