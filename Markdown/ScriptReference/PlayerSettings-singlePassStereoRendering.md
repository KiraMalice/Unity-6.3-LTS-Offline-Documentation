---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings-singlePassStereoRendering.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings-singlePassStereoRendering.html"
source_sha256: 5b1db8c95a00e715d148611ed726cc501e372f76751c04d9577dfb93d99e90c9
---

**Method group is Obsolete**

# [PlayerSettings](PlayerSettings.md).singlePassStereoRendering

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
Obsolete 

public static bool singlePassStereoRendering;
```

### Description

Should Unity support single-pass stereo rendering?

This enables single-pass rendering support for VR devices, which improves stereo rendering performance. For single-pass rendering shaders will be compiled with the UNITY\_SINGLE\_PASS\_STEREO option set to 1.
