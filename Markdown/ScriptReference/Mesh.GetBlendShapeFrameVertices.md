---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Mesh.GetBlendShapeFrameVertices.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Mesh.GetBlendShapeFrameVertices.html"
source_sha256: 07376959f91086846d7514e41f6f64073e86bea676bc542c8880538ade85fb4b
---

# [Mesh](Mesh.md).GetBlendShapeFrameVertices

[Switch to Manual](../Manual/class-Mesh.md "Go to Mesh Component in the Manual")

## Declaration

```csharp
public void GetBlendShapeFrameVertices(int shapeIndex,
int frameIndex,
Vector3[] deltaVertices,
Vector3[] deltaNormals,
Vector3[] deltaTangents);
```

### Parameters

| Parameter | Description |
| --- | --- |
| shapeIndex | The shape index of the frame. |
| frameIndex | The frame index to get the weight from. |
| deltaVertices | Delta vertices output array for the frame being retreived. |
| deltaNormals | Delta normals output array for the frame being retreived. |
| deltaTangents | Delta tangents output array for the frame being retreived. |

### Description

Retreives `deltaVertices`, `deltaNormals` and `deltaTangents` of a blend shape frame.

`deltaVetrices`, `deltaNormals` and `deltaTangents` arrays must be of size = [Mesh.vertexCount](Mesh-vertexCount.md). Add Mesh vertices, normals or tangents to convert from frame deltas to full vectors. `deltaNormals` or `deltaTangents` may be set to null if there is no normals or tangents to be retreived for a frame.
