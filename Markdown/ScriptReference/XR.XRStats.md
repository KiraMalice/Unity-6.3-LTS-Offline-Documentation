---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.XRStats.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.XRStats.html"
source_sha256: 16c51122385c803bf6b4e2d65d4ea3cfaa55e0f3273892c08ff9bc3354a4aa54
---

**Method group is Obsolete**

# XRStats

class in
UnityEngine.XR

/

Implemented in:[UnityEngine.VRModule](UnityEngine.VRModule.md)

## Declaration

```csharp
Obsolete
```

### Description

Timing and other statistics from the XR subsystem.

Some XR SDKs provide access to additional timing and other statistics. These can be used by games and applications for profiling and dynamic performance adjustments. For example, modifying [XRSettings.eyeTextureResolutionScale](XR.XRSettings-eyeTextureResolutionScale.md) or [XRSettings.renderViewportScale](XR.XRSettings-renderViewportScale.md) during runtime can improve performance. This class exposes a set of information that can be optionally reported by SDKs. Make sure to use the return values of any methods to know whether the data is being reported by the SDK or not.
