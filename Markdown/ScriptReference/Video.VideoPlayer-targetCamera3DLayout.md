---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Video.VideoPlayer-targetCamera3DLayout.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Video.VideoPlayer-targetCamera3DLayout.html"
source_sha256: 1d657fe530969d0ae8af8e1e247073dde4930a8f10cc847e24c827a6814759fc
---

# [VideoPlayer](Video.VideoPlayer.md).targetCamera3DLayout

## Declaration

```csharp
public Video.Video3DLayout targetCamera3DLayout;
```

### Description

Type of 3D content contained in the source video media.

When stereoscopic rendering is used, the rendering for each eye samples the correct half of the video according to this setting. This setting is only used when [VideoPlayer.renderMode](Video.VideoPlayer-renderMode.md) is set to either Video.VideoTarget.CameraBackPlane or Video.VideoTarget.CameraFrontPlane.
