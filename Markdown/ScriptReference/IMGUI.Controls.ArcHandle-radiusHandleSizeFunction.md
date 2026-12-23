---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/IMGUI.Controls.ArcHandle-radiusHandleSizeFunction.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/IMGUI.Controls.ArcHandle-radiusHandleSizeFunction.html"
source_sha256: 51d4efe42dc086720262237b36d54d73c6805cf78b57511af7be74430b1b6928
---

# [ArcHandle](IMGUI.Controls.ArcHandle.md).radiusHandleSizeFunction

## Declaration

```csharp
public Handles.SizeFunction radiusHandleSizeFunction;
```

### Description

The [SizeFunction](Handles.SizeFunction.md) to specify how large the angle control handle should be.

Defaults to [DefaultRadiusHandleSizeFunction](IMGUI.Controls.ArcHandle.DefaultRadiusHandleSizeFunction.md) for new instances of [ArcHandle](IMGUI.Controls.ArcHandle.md). The radius handle will be drawn with a size of `0` if a value of `null` is assigned.  
  
Additional resources: [radiusHandleDrawFunction](IMGUI.Controls.ArcHandle-radiusHandleDrawFunction.md).
