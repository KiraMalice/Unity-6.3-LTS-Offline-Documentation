---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mesh.GetVertexAttributes.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mesh.GetVertexAttributes.html"
source_sha256: c520d2c11b01f8a437baa458d7958c024c580dda5226b56c80fc8de181a95a12
---

# [Mesh](Mesh.md).GetVertexAttributes

[Switch to Manual](../Manual/class-Mesh.md "Go to Mesh Component in the Manual")

## Declaration

```csharp
public VertexAttributeDescriptor[] GetVertexAttributes();
```

### Returns

**VertexAttributeDescriptor[]**
Array of vertex attribute information.

### Description

Get information about vertex attributes of a Mesh.

Many of mesh vertex data attributes are optional, for example a mesh might contain only vertex positions, normals and one UV coordinate. Each attribute might use a different data type for storage. Use this function to query information about all attributes that describe vertices of this Mesh.  
  
The returned array contains as many elements as there are vertex attributes. For example, if a Mesh has [position](Mesh-vertices.md) and [normals](Mesh-normals.md) set up, but no other attributes, then the returned array will have two elements (one describing position,
the other describing normal).  
  
Additional resources: [VertexAttributeDescriptor](Rendering.VertexAttributeDescriptor.md), [HasVertexAttribute](Mesh.HasVertexAttribute.md), [SetVertexBufferParams](Mesh.SetVertexBufferParams.md).

---

## Declaration

```csharp
public int GetVertexAttributes(VertexAttributeDescriptor[] attributes);
```

## Declaration

```csharp
public int GetVertexAttributes(List<VertexAttributeDescriptor> attributes);
```

### Parameters

| Parameter | Description |
| --- | --- |
| attributes | Collection of vertex attributes to receive the results. |

### Returns

**int**
The number of vertex attributes returned in the attributes container.

### Description

Get information about vertex attributes of a Mesh, without memory allocations.

Use these overloads of the `GetVertexAttributes` function to avoid having to allocate a new
array each time the function is called. The `List` variant only allocates memory if the list does not have enough capacity
to hold all the vertex attributes. The array variant never allocates memory; if the array is too small then only a part of
all the vertex attributes is returned.  
  
Alternative way to query vertex attributes that does not need any memory allocations at all, is
to use [vertexAttributeCount](Mesh-vertexAttributeCount.md) and [GetVertexAttribute](Mesh.GetVertexAttribute.md) functions.
