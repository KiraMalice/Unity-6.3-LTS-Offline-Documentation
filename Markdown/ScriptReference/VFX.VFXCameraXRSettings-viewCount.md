---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/VFX.VFXCameraXRSettings-viewCount.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/VFX.VFXCameraXRSettings-viewCount.html"
source_sha256: c25274ba9c5c08f6a914cae989cae0759911c52babdc6d1fe4bdd4814d554801
---

# [VFXCameraXRSettings](VFX.VFXCameraXRSettings.md).viewCount

## Declaration

```csharp
public uint viewCount;
```

### Description

The number of views to render in the pass. In Unity, there are different methods of rendering a Camera in XR. For multiple pass rendering, `viewTotal` is 2 and viewCount will be 1. For other XR rendering methods, both `viewTotal` and `viewCount` are 2.
