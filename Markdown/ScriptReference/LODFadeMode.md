---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LODFadeMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LODFadeMode.html"
source_sha256: b4c35c7786b89a9aed62b115b5f2decbba98aeaee88f83b16207bcdc961890a9
---

# LODFadeMode

enumeration

## Declaration

```csharp

```

### Description

The LOD (level of detail) fade modes. Modes other than [LODFadeMode.None](LODFadeMode.None.md) will result in Unity calculating a blend factor for blending/interpolating between two neighbouring LODs and pass it to your shader.

### Properties

| Property | Description |
| --- | --- |
| [None](LODFadeMode.None.md) | Indicates the LOD fading is turned off. |
| [CrossFade](LODFadeMode.CrossFade.md) | Perform cross-fade style blending between the current LOD and the next LOD if the distance to camera falls in the range specified by the LOD.fadeTransitionWidth of each LOD. |
| [SpeedTree](LODFadeMode.SpeedTree.md) | By specifying this mode, your LODGroup will perform a SpeedTree-style LOD fading scheme:For all the mesh LODs other than the last (most crude) mesh LOD, the fade factor is calculated as the percentage of the object's current screen height, compared to the whole range of the LOD. It is 1, if the camera is right at the position where the previous LOD switches out and 0, if the next LOD is just about to switch in.For the last mesh LOD and the billboard LOD, the cross-fade mode is used. |
