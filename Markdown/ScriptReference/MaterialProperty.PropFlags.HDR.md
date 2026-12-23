---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MaterialProperty.PropFlags.HDR.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MaterialProperty.PropFlags.HDR.html"
source_sha256: 195c9696b722887a2abde5933d6d9b5e2414dff9c5850a0a9819f0811b23aad9
---

**Method group is Obsolete**

# [MaterialProperty.PropFlags](MaterialProperty.PropFlags.md).HDR

## Declaration

```csharp
Obsolete
```

### Description

Signifies that values of this property contain High Dynamic Range (HDR) data.

When this flag is set, the default material Inspector will display warning if incompatible data was assigned in the Material. For instance default material Inspector will warn and suggest to fix the texture that contain alpha channel (unsupported in HDR textures). This corresponds to "[HDR]" attribute in front
of property in the shader code.
