---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.JointAngularLimitHandle-angleHandleSizeFunction.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.JointAngularLimitHandle-angleHandleSizeFunction.html"
source_sha256: 6c6a2868bbfc310af8edfdbf573075114a9e94cf37f6d7dcc7468bb266845aa1
---

# [JointAngularLimitHandle](IMGUI.Controls.JointAngularLimitHandle.md).angleHandleSizeFunction

## Declaration

```csharp
public Handles.SizeFunction angleHandleSizeFunction;
```

### Description

The [SizeFunction](Handles.SizeFunction.md) to specify how large the angle control handle should be.

Defaults to [ArcHandle.DefaultAngleHandleSizeFunction](IMGUI.Controls.ArcHandle.DefaultAngleHandleSizeFunction.md) for new instances of [JointAngularLimitHandle](IMGUI.Controls.JointAngularLimitHandle.md). The angle handle will be drawn with a size of `0` if a value of `null` is assigned.  
  
Additional resources: [angleHandleDrawFunction](IMGUI.Controls.JointAngularLimitHandle-angleHandleDrawFunction.md).
