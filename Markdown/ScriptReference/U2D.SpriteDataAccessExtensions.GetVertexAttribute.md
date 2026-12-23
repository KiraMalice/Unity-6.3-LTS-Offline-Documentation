---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/U2D.SpriteDataAccessExtensions.GetVertexAttribute.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/U2D.SpriteDataAccessExtensions.GetVertexAttribute.html"
source_sha256: ff57fc010ca700032bf869b4b22d7aee0d570665dbcd66a49386d565d2bdb3c8
---

# [SpriteDataAccessExtensions](U2D.SpriteDataAccessExtensions.md).GetVertexAttribute

## Declaration

```csharp
public static NativeSlice<T> GetVertexAttribute(Sprite sprite,
Rendering.VertexAttribute channel);
```

### Returns

**NativeSlice<T>**
A read-only list of.

### Description

Retrieves a strided accessor to the internal vertex attributes.

This is the only way to access all the various channels of the vertex attributes.  
  
Here are the types corresponding to the VertexAttributes.  
  
Position -> Vector3  
  
Normal -> Vector3  
  
Color -> Color32  
  
UV0-3 -> Vector2  
  
Tangent -> Vector4.
