---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.PanelInputConfiguration-eventCameras.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.PanelInputConfiguration-eventCameras.html"
source_sha256: 29fd97a35250f910485f6ef98fa038c2071bdf3c863d962a5c262e3348b3b037
---

# [PanelInputConfiguration](UIElements.PanelInputConfiguration.md).eventCameras

## Declaration

```csharp
public Camera[] eventCameras;
```

### Description

The list of Event Cameras used to transform screen positions into world-space rays.

If multiple Event Cameras are specified, the Event Cameras are processed sequentially
until one of the cameras produces a ray that hits a Collider.
  
  
If no Event Camera is specified, screen-based events are disabled.  
  
If World Space input is disabled, this property has no effect.
