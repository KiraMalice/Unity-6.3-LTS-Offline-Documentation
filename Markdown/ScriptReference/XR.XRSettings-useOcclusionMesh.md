---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.XRSettings-useOcclusionMesh.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.XRSettings-useOcclusionMesh.html"
source_sha256: b5314200e34f355302a6de95b3b5dcb3a2110315e03731152fbdbb6da5cad870
---

# [XRSettings](XR.XRSettings.md).useOcclusionMesh

## Declaration

```csharp
public static bool useOcclusionMesh;
```

### Description

Specifies whether or not the occlusion mesh should be used when rendering. Enabled by default.

The occlusion mesh prevents GPU work from happening on portions of the eye texture that won't be visible in the HMD. Disabling this will lead to a decrease in GPU rendering performance. However, this may be needed to deal with certain features such as the grab pass.
