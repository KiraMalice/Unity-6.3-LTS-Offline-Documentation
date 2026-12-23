---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.MeshWriteData.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.MeshWriteData.html"
source_sha256: 568fd6906a6eb9e8baeb7472d7dacc53fe8414da9b15941c12aa895ce3eb7783
---

# MeshWriteData

class in
UnityEngine.UIElements

/

Implemented in:[UnityEngine.UIElementsModule](UnityEngine.UIElementsModule.md)

## Declaration

```csharp

```

### Description

Represents the vertex and index data allocated for drawing the content of a [VisualElement](UIElements.VisualElement.md).

You can use this object to fill the values for the vertices and indices only during a callback to the [VisualElement.generateVisualContent](UIElements.VisualElement-generateVisualContent.md) delegate. Do not store the passed [MeshWriteData](UIElements.MeshWriteData.md) outside the scope of [VisualElement.generateVisualContent](UIElements.VisualElement-generateVisualContent.md) as Unity could recycle it for other callbacks.

### Properties

| Property | Description |
| --- | --- |
| [indexCount](UIElements.MeshWriteData-indexCount.md) | The number of indices successfully allocated for VisualElement content drawing. |
| [vertexCount](UIElements.MeshWriteData-vertexCount.md) | The number of vertices successfully allocated for VisualElement content drawing. |

### Public Methods

| Method | Description |
| --- | --- |
| [SetAllIndices](UIElements.MeshWriteData.SetAllIndices.md) | Fills the values of the allocated indices with values copied directly from an array. Each 3 consecutive indices form a single triangle. |
| [SetAllVertices](UIElements.MeshWriteData.SetAllVertices.md) | Fills the values of the allocated vertices with values copied directly from an array. When this method is called, it is not possible to use SetNextVertex to fill the allocated vertices array. |
| [SetNextIndex](UIElements.MeshWriteData.SetNextIndex.md) | Assigns the value of the next index of the allocated indices list. |
| [SetNextVertex](UIElements.MeshWriteData.SetNextVertex.md) | Assigns the value of the next vertex of the allocated vertices list. |
