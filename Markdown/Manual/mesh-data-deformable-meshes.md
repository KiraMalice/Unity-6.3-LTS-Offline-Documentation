---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/mesh-data-deformable-meshes.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/mesh-data-deformable-meshes.html"
source_sha256: 6f9214cce2b3a6835d6a975060c509137835e41f1a184b31283ee01d17e8292d
---

# Mesh data for deformable meshes

Deformable meshes hold data specific to the deformation of the mesh. Deformable meshes contain either:

- [Blend shapes](#blend-shapes): Data that describes different deformed versions of the mesh, for use with animation.
- [Bind poses](#bind-poses): Data that describes the “base” pose of the skeleton in a skinned mesh.

## Blend shapes

Blend shapes describe versions of the mesh that are deformed into different shapes. Unity interpolates between these shapes. You use blend shapes for [morph target animation](https://en.wikipedia.org/wiki/Morph_target_animation), which is a common technique for facial animation.

Blend shape data is stored as blend shape vertices. Blend shape data is “sparse”. This means that there isn’t a blend shape vertex for every mesh vertex; there is only a corresponding blend shape vertex if the mesh vertex deforms.

A blend shape vertex contains deltas for position, normal, and tangent, and an index value. The meaning of the index value depends on how you request the data.

In the `Mesh` class, you can access blend shape vertex data with [Mesh.GetBlendShapeBuffer](../ScriptReference/Mesh.GetBlendShapeBuffer.md). This returns a [GraphicsBuffer](../ScriptReference/GraphicsBuffer.md) that provides access to the blend shape vertex data on the GPU. This method allows you to choose between two different buffers; one that orders the data by blend shape, and one that orders the data by mesh vertex. The choice of buffer determines the meaning of the index value and the layout of the data in the buffer. For more information on buffer layouts, see [BlendShapeBufferLayout](../ScriptReference/Rendering.BlendShapeBufferLayout.md).

For information on using blend shapes with animations, see [Working with blend shapes](BlendShapes.md).

This data is optional.

## Bind poses

In a skinned mesh, the **bind pose** of a bone describes its position when the skeleton is in its default position (also called its bind pose or rest pose).

In the `Mesh` class, you can get and set this data with [Mesh.bindposes](../ScriptReference/Mesh-bindposes.md). Each element contains data for the bone with the same index.

This data is required for skinned meshes.
