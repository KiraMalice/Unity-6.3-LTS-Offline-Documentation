---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LowLevelPhysics2D.PhysicsBody.TransformWriteMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LowLevelPhysics2D.PhysicsBody.TransformWriteMode.html"
source_sha256: 734eea3968b111e7b0ba8bdbb4297ad20e919a5b1a28e8f4deddce4fa9832f07
---

# TransformWriteMode

enumeration

## Declaration

```csharp

```

### Description

The method used to Write the body pose to the Transform.
See [PhysicsWorld.transformWriteMode](LowLevelPhysics2D.PhysicsWorld-transformWriteMode.md).

### Properties

| Property | Description |
| --- | --- |
| [Current](LowLevelPhysics2D.PhysicsBody.TransformWriteMode.Current.md) | The current body pose will be written to the Transform. |
| [Interpolate](LowLevelPhysics2D.PhysicsBody.TransformWriteMode.Interpolate.md) | The interpolated pose from the previous body pose to the current body pose will be written to the Transform. The transform pose is essentially historic. |
| [Extrapolate](LowLevelPhysics2D.PhysicsBody.TransformWriteMode.Extrapolate.md) | The pose extrapolated from the current body pose to a future pose based upon the current linear/angular velocities will be written to the Transform. The transform pose is essentially predictive. |
| [Off](LowLevelPhysics2D.PhysicsBody.TransformWriteMode.Off.md) | This body pose won't be written to the Transform. |
