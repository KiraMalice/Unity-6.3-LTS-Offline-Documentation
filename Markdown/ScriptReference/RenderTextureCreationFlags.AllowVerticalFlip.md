---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/RenderTextureCreationFlags.AllowVerticalFlip.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/RenderTextureCreationFlags.AllowVerticalFlip.html"
source_sha256: ebb8bbad4f52fb361d2158721cfadd931d4021247b379a2fa8d57231bd658bfd
---

# [RenderTextureCreationFlags](RenderTextureCreationFlags.md).AllowVerticalFlip

## Declaration

```csharp

```

### Description

Clear this flag when a RenderTexture is a VR eye texture and the device does not automatically flip the texture when being displayed. This is platform specific and
It is set by default. This flag is only cleared when part of a RenderTextureDesc that is returned from GetDefaultVREyeTextureDesc or other VR functions that return a RenderTextureDesc. Currently, only Hololens eye textures need to clear this flag.
