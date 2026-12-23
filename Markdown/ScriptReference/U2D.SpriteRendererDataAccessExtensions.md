---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/U2D.SpriteRendererDataAccessExtensions.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/U2D.SpriteRendererDataAccessExtensions.html"
source_sha256: 17ebb6e0447cbf6f4c5504a7a4ffc25df0f599af0d42b3a1be00102fcbfde2fd
---

# SpriteRendererDataAccessExtensions

class in
UnityEngine.U2D

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

A list of methods that allow the caller to override what the SpriteRenderer renders.

This feature is used mainly in the Sprite Animation feature. The SpriteSkin component gets the deformable buffer and deforms it using the skin weights and bones. After the deformation is complete, the Sprite Renderer uses it to render the Sprite instead of the Sprite's original mesh.

### Static Methods

| Method | Description |
| --- | --- |
| [DeactivateDeformableBuffer](U2D.SpriteRendererDataAccessExtensions.DeactivateDeformableBuffer.md) | Stop using the deformable buffer to render the Sprite and use the original mesh instead. |
| [GetShaderUserValue](U2D.SpriteRendererDataAccessExtensions.GetShaderUserValue.md) | Returns the custom value assigned to this renderer. |
| [SetShaderUserValue](U2D.SpriteRendererDataAccessExtensions.SetShaderUserValue.md) | Assign a custom value to this renderer. |
