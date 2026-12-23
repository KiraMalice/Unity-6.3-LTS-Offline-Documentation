---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ParticleSystemVertexStream.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ParticleSystemVertexStream.html"
source_sha256: df22cfeea517c736a0e70ae1bff7ac5e8ea44da022eb8f18de76817ed61a544f
---

# ParticleSystemVertexStream

enumeration

## Declaration

```csharp

```

### Description

All possible Particle System vertex shader inputs.

### Properties

| Property | Description |
| --- | --- |
| [Position](ParticleSystemVertexStream.Position.md) | The position of each particle vertex, in world space. |
| [Normal](ParticleSystemVertexStream.Normal.md) | The vertex normal of each particle. |
| [Tangent](ParticleSystemVertexStream.Tangent.md) | The tangent vector for each particle (for normal mapping). |
| [Color](ParticleSystemVertexStream.Color.md) | The color of each particle. |
| [UV](ParticleSystemVertexStream.UV.md) | The first UV stream of each particle. |
| [UV2](ParticleSystemVertexStream.UV2.md) | The second UV stream of each particle. |
| [UV3](ParticleSystemVertexStream.UV3.md) | The third UV stream of each particle (only for meshes). |
| [UV4](ParticleSystemVertexStream.UV4.md) | The fourth UV stream of each particle (only for meshes). |
| [AnimBlend](ParticleSystemVertexStream.AnimBlend.md) | The amount to blend between animated texture frames, from 0 to 1. |
| [AnimFrame](ParticleSystemVertexStream.AnimFrame.md) | The current animation frame index of each particle. |
| [Center](ParticleSystemVertexStream.Center.md) | The center position of the entire particle, in world space. |
| [VertexID](ParticleSystemVertexStream.VertexID.md) | The vertex ID of each particle. |
| [SizeX](ParticleSystemVertexStream.SizeX.md) | The X axis size of each particle. |
| [SizeXY](ParticleSystemVertexStream.SizeXY.md) | The X and Y axis sizes of each particle. |
| [SizeXYZ](ParticleSystemVertexStream.SizeXYZ.md) | The 3D size of each particle. |
| [Rotation](ParticleSystemVertexStream.Rotation.md) | The Z axis rotation of each particle. |
| [Rotation3D](ParticleSystemVertexStream.Rotation3D.md) | The 3D rotation of each particle. |
| [RotationSpeed](ParticleSystemVertexStream.RotationSpeed.md) | The Z axis rotational speed of each particle. |
| [RotationSpeed3D](ParticleSystemVertexStream.RotationSpeed3D.md) | The 3D rotational speed of each particle. |
| [Velocity](ParticleSystemVertexStream.Velocity.md) | The velocity of each particle, in world space. |
| [Speed](ParticleSystemVertexStream.Speed.md) | The speed of each particle, calculated by taking the magnitude of the velocity. |
| [AgePercent](ParticleSystemVertexStream.AgePercent.md) | The normalized age of each particle, from 0 to 1. |
| [InvStartLifetime](ParticleSystemVertexStream.InvStartLifetime.md) | The reciprocal of the starting lifetime, in seconds (1.0f / startLifetime). |
| [StableRandomX](ParticleSystemVertexStream.StableRandomX.md) | A random number for each particle, which remains constant during their lifetime. |
| [StableRandomXY](ParticleSystemVertexStream.StableRandomXY.md) | Two random numbers for each particle, which remain constant during their lifetime. |
| [StableRandomXYZ](ParticleSystemVertexStream.StableRandomXYZ.md) | Three random numbers for each particle, which remain constant during their lifetime. |
| [StableRandomXYZW](ParticleSystemVertexStream.StableRandomXYZW.md) | Four random numbers for each particle, which remain constant during their lifetime. |
| [VaryingRandomX](ParticleSystemVertexStream.VaryingRandomX.md) | A random number for each particle, which changes during their lifetime. |
| [VaryingRandomXY](ParticleSystemVertexStream.VaryingRandomXY.md) | Two random numbers for each particle, which change during their lifetime. |
| [VaryingRandomXYZ](ParticleSystemVertexStream.VaryingRandomXYZ.md) | Three random numbers for each particle, which change during their lifetime. |
| [VaryingRandomXYZW](ParticleSystemVertexStream.VaryingRandomXYZW.md) | Four random numbers for each particle, which change during their lifetime. |
| [Custom1X](ParticleSystemVertexStream.Custom1X.md) | One custom value for each particle, defined by the Custom Data Module, or ParticleSystem.SetCustomParticleData. |
| [Custom1XY](ParticleSystemVertexStream.Custom1XY.md) | Two custom values for each particle, defined by the Custom Data Module, or ParticleSystem.SetCustomParticleData. |
| [Custom1XYZ](ParticleSystemVertexStream.Custom1XYZ.md) | Three custom values for each particle, defined by the Custom Data Module, or ParticleSystem.SetCustomParticleData. |
| [Custom1XYZW](ParticleSystemVertexStream.Custom1XYZW.md) | Four custom values for each particle, defined by the Custom Data Module, or ParticleSystem.SetCustomParticleData. |
| [Custom2X](ParticleSystemVertexStream.Custom2X.md) | One custom value for each particle, defined by the Custom Data Module, or ParticleSystem.SetCustomParticleData. |
| [Custom2XY](ParticleSystemVertexStream.Custom2XY.md) | Two custom values for each particle, defined by the Custom Data Module, or ParticleSystem.SetCustomParticleData. |
| [Custom2XYZ](ParticleSystemVertexStream.Custom2XYZ.md) | Three custom values for each particle, defined by the Custom Data Module, or ParticleSystem.SetCustomParticleData. |
| [Custom2XYZW](ParticleSystemVertexStream.Custom2XYZW.md) | Four custom values for each particle, defined by the Custom Data Module, or ParticleSystem.SetCustomParticleData. |
| [NoiseSumX](ParticleSystemVertexStream.NoiseSumX.md) | The accumulated X axis noise, over the lifetime of the particle. |
| [NoiseSumXY](ParticleSystemVertexStream.NoiseSumXY.md) | The accumulated X and Y axis noise, over the lifetime of the particle. |
| [NoiseSumXYZ](ParticleSystemVertexStream.NoiseSumXYZ.md) | The accumulated 3D noise, over the lifetime of the particle. |
| [NoiseImpulseX](ParticleSystemVertexStream.NoiseImpulseX.md) | The X axis noise on the current frame. |
| [NoiseImpulseXY](ParticleSystemVertexStream.NoiseImpulseXY.md) | The X and Y axis noise on the current frame. |
| [NoiseImpulseXYZ](ParticleSystemVertexStream.NoiseImpulseXYZ.md) | The 3D noise on the current frame. |
| [MeshIndex](ParticleSystemVertexStream.MeshIndex.md) | The index of the mesh used by the current particle. |
| [ParticleIndex](ParticleSystemVertexStream.ParticleIndex.md) | The index of the current particle in the particle data array. |
| [ColorPackedAsTwoFloats](ParticleSystemVertexStream.ColorPackedAsTwoFloats.md) | The color of each particle, packed in a special format to allow decoding on GPUs that do not support bit-packing operations. |
| [MeshAxisOfRotation](ParticleSystemVertexStream.MeshAxisOfRotation.md) | The axis of rotation used by mesh particles when not using 3D rotation. |
| [NextTrailCenter](ParticleSystemVertexStream.NextTrailCenter.md) | The center of the next trail position, connected to the current position. |
| [PreviousTrailCenter](ParticleSystemVertexStream.PreviousTrailCenter.md) | The center of the previous trail position, connected to the current position. |
| [PercentageAlongTrail](ParticleSystemVertexStream.PercentageAlongTrail.md) | The percentage along the trail, in the range 0-1. |
| [TrailWidth](ParticleSystemVertexStream.TrailWidth.md) | The width of the trail. |
