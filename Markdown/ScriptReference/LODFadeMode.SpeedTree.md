---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/LODFadeMode.SpeedTree.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/LODFadeMode.SpeedTree.html"
source_sha256: 7122c8a21574196aa27be27a3ca13fbecf98f1bb736fa588026b6902239c1c19
---

# [LODFadeMode](LODFadeMode.md).SpeedTree

## Declaration

```csharp

```

### Description

By specifying this mode, your LODGroup will perform a SpeedTree-style LOD fading scheme:  

- For all the mesh LODs other than the last (most crude) mesh LOD, the fade factor is calculated as the percentage of the object's current screen height, compared to the whole range of the LOD. It is 1, if the camera is right at the position where the previous LOD switches out and 0, if the next LOD is just about to switch in.
- For the last mesh LOD and the billboard LOD, the cross-fade mode is used.
