---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Camera-forceIntoRenderTexture.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Camera-forceIntoRenderTexture.html"
source_sha256: cfa65a0cdaf8fbafe14c61fb32d6b8b58f15d29fd15f844f1073e9b3e6b77104
---

# [Camera](Camera.md).forceIntoRenderTexture

[Switch to Manual](../Manual/class-Camera.md "Go to Camera Component in the Manual")

## Declaration

```csharp
public bool forceIntoRenderTexture;
```

### Description

Should camera rendering be forced into a RenderTexture.

If set to true camera rendering will always happen into a RenderTexture instead of direct into the backbuffer. This can be useful if you have no image effects but want to use command buffers to act on the current rendering target.
