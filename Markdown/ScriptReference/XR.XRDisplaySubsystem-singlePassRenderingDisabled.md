---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/XR.XRDisplaySubsystem-singlePassRenderingDisabled.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/XR.XRDisplaySubsystem-singlePassRenderingDisabled.html"
source_sha256: 05bcc0aae19b1316d0198b3eae9898494b0832ec1a0929a7e89e5f6c1f7c86d9
---

**Method group is Obsolete**

# [XRDisplaySubsystem](XR.XRDisplaySubsystem.md).singlePassRenderingDisabled

## Declaration

```csharp
Obsolete 

public bool singlePassRenderingDisabled;
```

### Description

Returns true when single pass stereo rendering is disabled and returns false if otherwise.

Set this property to true when your Project doesn't support single pass stereo rendering. Unity will render your Scene with multiple passes. Unity also disables single pass stereo rendering when it cannot detect supported hardware or locate the required drivers. Additional resources: [Single Pass Stereo Rendering](../Manual/SinglePassStereoRendering.md)
