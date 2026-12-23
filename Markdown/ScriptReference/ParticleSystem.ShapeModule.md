---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystem.ShapeModule.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystem.ShapeModule.html"
source_sha256: c129035ad9bff611dace2f683dc793b52ac7999a1bcd1bc00e33f274ebb9c08a
---

# ShapeModule

struct in
UnityEngine

/

Implemented in:[UnityEngine.ParticleSystemModule](UnityEngine.ParticleSystemModule.md)

[Switch to Manual](../Manual/class-ParticleSystem.md "Go to ParticleSystem Component in the Manual")

## Declaration

```csharp

```

### Description

Script interface for the ShapeModule.

Configures the initial positions and directions of particles.  
  
Additional resources: [ParticleSystem](ParticleSystem.md), [ParticleSystem.shape](ParticleSystem-shape.md).

### Properties

| Property | Description |
| --- | --- |
| [alignToDirection](ParticleSystem.ShapeModule-alignToDirection.md) | Align particles based on their initial direction of travel. |
| [angle](ParticleSystem.ShapeModule-angle.md) | Angle of the cone to emit particles from. |
| [arc](ParticleSystem.ShapeModule-arc.md) | Angle of the circle arc to emit particles from. |
| [arcMode](ParticleSystem.ShapeModule-arcMode.md) | The mode that Unity uses to generate particles around the arc. |
| [arcSpeed](ParticleSystem.ShapeModule-arcSpeed.md) | In animated modes, this determines how quickly the particle emission position moves around the arc. |
| [arcSpeedMultiplier](ParticleSystem.ShapeModule-arcSpeedMultiplier.md) | A multiplier of the arc speed of the particle emission shape. |
| [arcSpread](ParticleSystem.ShapeModule-arcSpread.md) | Control the gap between particle emission points around the arc. |
| [boxThickness](ParticleSystem.ShapeModule-boxThickness.md) | Thickness of the box to emit particles from. |
| [donutRadius](ParticleSystem.ShapeModule-donutRadius.md) | The thickness of the Donut shape to emit particles from. |
| [enabled](ParticleSystem.ShapeModule-enabled.md) | Specifies whether the ShapeModule is enabled or disabled. |
| [length](ParticleSystem.ShapeModule-length.md) | Length of the cone to emit particles from. |
| [mesh](ParticleSystem.ShapeModule-mesh.md) | Mesh to emit particles from. |
| [meshMaterialIndex](ParticleSystem.ShapeModule-meshMaterialIndex.md) | Emit particles from a single Material of a Mesh. |
| [meshRenderer](ParticleSystem.ShapeModule-meshRenderer.md) | MeshRenderer to emit particles from. |
| [meshShapeType](ParticleSystem.ShapeModule-meshShapeType.md) | Where on the Mesh to emit particles from. |
| [meshSpawnMode](ParticleSystem.ShapeModule-meshSpawnMode.md) | The mode to use to generate particles on a Mesh. |
| [meshSpawnSpeed](ParticleSystem.ShapeModule-meshSpawnSpeed.md) | In animated modes, this determines how quickly the particle emission position moves across the Mesh. |
| [meshSpawnSpeedMultiplier](ParticleSystem.ShapeModule-meshSpawnSpeedMultiplier.md) | A multiplier of the Mesh spawn speed. |
| [meshSpawnSpread](ParticleSystem.ShapeModule-meshSpawnSpread.md) | Control the gap between particle emission points across the Mesh. |
| [normalOffset](ParticleSystem.ShapeModule-normalOffset.md) | Move particles away from the surface of the source Mesh. |
| [position](ParticleSystem.ShapeModule-position.md) | Apply an offset to the position from which the system emits particles. |
| [radius](ParticleSystem.ShapeModule-radius.md) | Radius of the shape to emit particles from. |
| [radiusMode](ParticleSystem.ShapeModule-radiusMode.md) | The mode to use to generate particles along the radius. |
| [radiusSpeed](ParticleSystem.ShapeModule-radiusSpeed.md) | In animated modes, this determines how quickly the particle emission position moves along the radius. |
| [radiusSpeedMultiplier](ParticleSystem.ShapeModule-radiusSpeedMultiplier.md) | A multiplier of the radius speed of the particle emission shape. |
| [radiusSpread](ParticleSystem.ShapeModule-radiusSpread.md) | Control the gap between particle emission points along the radius. |
| [radiusThickness](ParticleSystem.ShapeModule-radiusThickness.md) | Radius thickness of the shape's edge from which to emit particles. |
| [randomDirectionAmount](ParticleSystem.ShapeModule-randomDirectionAmount.md) | Randomizes the starting direction of particles. |
| [randomPositionAmount](ParticleSystem.ShapeModule-randomPositionAmount.md) | Randomizes the starting position of particles. |
| [rotation](ParticleSystem.ShapeModule-rotation.md) | Apply a rotation to the shape from which the system emits particles. |
| [scale](ParticleSystem.ShapeModule-scale.md) | Apply scale to the shape from which the system emits particles. |
| [shapeType](ParticleSystem.ShapeModule-shapeType.md) | The type of shape to emit particles from. |
| [skinnedMeshRenderer](ParticleSystem.ShapeModule-skinnedMeshRenderer.md) | SkinnedMeshRenderer to emit particles from. |
| [sphericalDirectionAmount](ParticleSystem.ShapeModule-sphericalDirectionAmount.md) | Makes particles move in a spherical direction from their starting point. |
| [sprite](ParticleSystem.ShapeModule-sprite.md) | Sprite to emit particles from. |
| [spriteRenderer](ParticleSystem.ShapeModule-spriteRenderer.md) | SpriteRenderer to emit particles from. |
| [texture](ParticleSystem.ShapeModule-texture.md) | Specifies a Texture to tint the particle's start colors. |
| [textureAlphaAffectsParticles](ParticleSystem.ShapeModule-textureAlphaAffectsParticles.md) | When enabled, the system applies the alpha channel of the Texture to the particle alpha when the particle spawns. |
| [textureBilinearFiltering](ParticleSystem.ShapeModule-textureBilinearFiltering.md) | When enabled, the system takes four neighboring samples from the Texture then combines them to give the final particle value. |
| [textureClipChannel](ParticleSystem.ShapeModule-textureClipChannel.md) | Selects which channel of the Texture to use for discarding particles. |
| [textureClipThreshold](ParticleSystem.ShapeModule-textureClipThreshold.md) | Discards particles when they spawn on an area of the Texture with a value lower than this threshold. |
| [textureColorAffectsParticles](ParticleSystem.ShapeModule-textureColorAffectsParticles.md) | When enabled, the system applies the RGB channels of the Texture to the particle color when the particle spawns. |
| [textureUVChannel](ParticleSystem.ShapeModule-textureUVChannel.md) | When using a Mesh as a source shape type, this option controls which UV channel on the Mesh to use for reading the source Texture. |
| [useMeshColors](ParticleSystem.ShapeModule-useMeshColors.md) | Modulate the particle colors with the vertex colors, or the Material color if no vertex colors exist. |
| [useMeshMaterialIndex](ParticleSystem.ShapeModule-useMeshMaterialIndex.md) | Emit particles from a single Material, or the whole Mesh. |
