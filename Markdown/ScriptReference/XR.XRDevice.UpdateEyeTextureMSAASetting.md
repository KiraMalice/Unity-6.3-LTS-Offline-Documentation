---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.XRDevice.UpdateEyeTextureMSAASetting.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.XRDevice.UpdateEyeTextureMSAASetting.html"
source_sha256: a3778f9a0445e97043268a3c3202e5ca082791105209479ba2a19dad63305200
---

**Method group is Obsolete**

# [XRDevice](XR.XRDevice.md).UpdateEyeTextureMSAASetting

## Declaration

```csharp
Obsolete 


public static void UpdateEyeTextureMSAASetting();
```

### Returns

**void**
Nothing.

### Description

Recreates the XR platform's eye texture swap chain with the appropriate anti-aliasing sample count. The reallocation of the eye texture will only occur if the MSAA quality setting's sample count is different from the sample count of the current eye texture. Reallocations of the eye textures will happen at the beginning of the next frame. This is an expensive operation and should only be used when necessary.
