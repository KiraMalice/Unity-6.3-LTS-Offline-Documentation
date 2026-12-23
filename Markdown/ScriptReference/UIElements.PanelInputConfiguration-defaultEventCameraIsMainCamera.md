---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.PanelInputConfiguration-defaultEventCameraIsMainCamera.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.PanelInputConfiguration-defaultEventCameraIsMainCamera.html"
source_sha256: b093e60b3896ebfdcd97aace3ee49b59d505866a570dd15e74b3da00e3a9ea33
---

# [PanelInputConfiguration](UIElements.PanelInputConfiguration.md).defaultEventCameraIsMainCamera

## Declaration

```csharp
public bool defaultEventCameraIsMainCamera;
```

### Description

This option is enabled by default, automatically selecting the Main Camera (if available) as the Event Camera
to transform screen positions into world-space rays.

If the Main Camera changes, the Event Camera is updated automatically with the new Camera.
  
  
If no Main Camera is active, screen-based events are disabled until a Main Camera becomes active again.
  
  
If World Space input is disabled, this property has no effect.
