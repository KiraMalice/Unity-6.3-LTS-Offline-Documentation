---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/U2D.SpriteDataAccessExtensions.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/U2D.SpriteDataAccessExtensions.html"
source_sha256: 3e544f8a75456c7c8ac452b16536a5e273796aa51d81be1e62775ee8362d38fd
---

# SpriteDataAccessExtensions

class in
UnityEngine.U2D

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

A list of methods designed for reading and writing to the rich internal data of a Sprite.

It is now possible to read and write to all the channels of the VertexAttribute, BoneWeight, BindPose and the SpriteBones of a Sprite.

### Static Methods

| Method | Description |
| --- | --- |
| [GetBindPoses](U2D.SpriteDataAccessExtensions.GetBindPoses.md) | Returns an array of BindPoses. |
| [GetBones](U2D.SpriteDataAccessExtensions.GetBones.md) | Returns a list of SpriteBone in this Sprite. |
| [GetIndices](U2D.SpriteDataAccessExtensions.GetIndices.md) | Returns a list of indices. This is the same as Sprite.triangle. |
| [GetVertexAttribute](U2D.SpriteDataAccessExtensions.GetVertexAttribute.md) | Retrieves a strided accessor to the internal vertex attributes. |
| [GetVertexCount](U2D.SpriteDataAccessExtensions.GetVertexCount.md) | Returns the number of vertices in this Sprite. |
| [HasVertexAttribute](U2D.SpriteDataAccessExtensions.HasVertexAttribute.md) | Checks if a specific channel exists for this Sprite. |
| [SetBindPoses](U2D.SpriteDataAccessExtensions.SetBindPoses.md) | Sets the bind poses for this Sprite. |
| [SetBones](U2D.SpriteDataAccessExtensions.SetBones.md) | Sets the SpriteBones for this Sprite. |
| [SetIndices](U2D.SpriteDataAccessExtensions.SetIndices.md) | Set the indices for this Sprite. This is the same as Sprite.triangle. |
| [SetVertexAttribute](U2D.SpriteDataAccessExtensions.SetVertexAttribute.md) | Sets a specific channel of the VertexAttribute. |
| [SetVertexCount](U2D.SpriteDataAccessExtensions.SetVertexCount.md) | Sets the vertex count. This resizes the internal buffer. It also preserves any configurations of VertexAttributes. |
