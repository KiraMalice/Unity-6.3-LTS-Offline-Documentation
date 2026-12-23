---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.JointAngularLimitHandle-angleHandleDrawFunction.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.JointAngularLimitHandle-angleHandleDrawFunction.html"
source_sha256: 485347398df615b115f97cc7c398bcc135a150762c7b467e007a6c7f6a258ec5
---

# [JointAngularLimitHandle](IMGUI.Controls.JointAngularLimitHandle.md).angleHandleDrawFunction

## Declaration

```csharp
public Handles.CapFunction angleHandleDrawFunction;
```

### Description

The [CapFunction](Handles.CapFunction.md) to use when displaying the angle control handle.

Defaults to [ArcHandle.DefaultAngleHandleDrawFunction](IMGUI.Controls.ArcHandle.DefaultAngleHandleDrawFunction.md) for new instances of [JointAngularLimitHandle](IMGUI.Controls.JointAngularLimitHandle.md). No angle handle will be drawn if a value of `null` is assigned.  
  
Additional resources: [angleHandleSizeFunction](IMGUI.Controls.JointAngularLimitHandle-angleHandleSizeFunction.md).
