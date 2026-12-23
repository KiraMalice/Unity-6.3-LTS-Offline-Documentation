---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Camera-allowHDR.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Camera-allowHDR.html"
source_sha256: 2dd8e40d8c7857b4055ed483c23d54b91994f22eb88f71dbfadf72951e020afd
---

# [Camera](Camera.md).allowHDR

[Switch to Manual](../Manual/class-Camera.md "Go to Camera Component in the Manual")

## Declaration

```csharp
public bool allowHDR;
```

### Description

High dynamic range rendering.

True if the camera is using HDR rendering and false if it is not. You can only enable HDR if it is also supported by the current [GraphicsTier](Rendering.GraphicsTier.md). You can only set a Graphics Tier in the Built-in Render Pipeline.  
  
Additional resources: [TierSettings.hdr](Rendering.TierSettings-hdr.md), [CameraHDRMode](Rendering.CameraHDRMode.md).
