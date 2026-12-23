---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RigidbodyInterpolation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RigidbodyInterpolation.html"
source_sha256: a462cae68e117541a6f83886eb0b62f78963ee9b167c5936ad7a5f728ac7ad6f
---

# RigidbodyInterpolation

enumeration

## Declaration

```csharp

```

### Description

[Rigidbody](Rigidbody.md) interpolation mode.

Interpolation calculates the pose of a Rigidbody in frames that fall between physics timestep updates, to reduce the appearance of visible jitter. It is particularly useful for player character GameObjects, and any other GameObject that the camera follows.
By default, interpolation is disabled. When interpolation or extrapolation is enabled, the physics system takes control of the Rigidbody's transform. For this reason, you should follow any direct (non-physics) change to the transform with a [Physics.SyncTransforms](Physics.SyncTransforms.md) call. Otherwise, Unity ignores any transform change that does not originate from the physics system.  
  
For the main characters or vehicles that are followed by the camera it is recommended to
use interpolation. For any other rigidbodies it is recommended not to use interpolation.  
  
Additional resources: [Rigidbody.interpolation](Rigidbody-interpolation.md).

### Properties

| Property | Description |
| --- | --- |
| [None](RigidbodyInterpolation.None.md) | No Interpolation. |
| [Interpolate](RigidbodyInterpolation.Interpolate.md) | Interpolation will always lag a little bit behind but can be smoother than extrapolation. |
| [Extrapolate](RigidbodyInterpolation.Extrapolate.md) | Extrapolation will predict the position of the rigidbody based on the current velocity. |
