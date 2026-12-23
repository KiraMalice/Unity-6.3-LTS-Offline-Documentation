---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.XRMirrorViewBlitMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.XRMirrorViewBlitMode.html"
source_sha256: f43a455d5635e53b4d854baaee2a49432c2fe0e4b42d1a12eaae4a91cf1ea1fe
---

# XRMirrorViewBlitMode

struct in
UnityEngine.XR

/

Implemented in:[UnityEngine.XRModule](UnityEngine.XRModule.md)

## Declaration

```csharp

```

### Description

Engine reserved blit modes. Blit mode capabilities should be queried from [XRDisplaySubsystemDescriptor.GetAvailableMirrorBlitModeCount](XR.XRDisplaySubsystemDescriptor.GetAvailableMirrorBlitModeCount.md) and [XRDisplaySubsystemDescriptor.GetMirrorBlitModeByIndex](XR.XRDisplaySubsystemDescriptor.GetMirrorBlitModeByIndex.md).

### Static Properties

| Property | Description |
| --- | --- |
| [Default](XR.XRMirrorViewBlitMode.Default.md) | Mirror view pass should blit platform default image to the mirror target. |
| [Distort](XR.XRMirrorViewBlitMode.Distort.md) | Mirror view pass should blit after distortion pass image to the mirror target. |
| [LeftEye](XR.XRMirrorViewBlitMode.LeftEye.md) | Mirror view pass should blit left eye image to the mirror target. |
| [MotionVectors](XR.XRMirrorViewBlitMode.MotionVectors.md) | Mirror view pass should blit left eye image and right eye image in a side-by-side fashion to the mirror target, displaying motion vectors. |
| [None](XR.XRMirrorViewBlitMode.None.md) | Mirror view pass should not be performed. |
| [RightEye](XR.XRMirrorViewBlitMode.RightEye.md) | Mirror view pass should blit right eye image to the mirror target. |
| [SideBySide](XR.XRMirrorViewBlitMode.SideBySide.md) | Mirror view pass should blit left eye image and right eye image in a side-by-side fashion to the mirror target. |
| [SideBySideOcclusionMesh](XR.XRMirrorViewBlitMode.SideBySideOcclusionMesh.md) | Mirror view pass should blit similar to side-by-side mode, but also showing not rendered pixels saved by the occlusion mesh. |
