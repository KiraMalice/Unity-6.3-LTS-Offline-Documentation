---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ReflectionProbe.RenderProbe.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ReflectionProbe.RenderProbe.html"
source_sha256: 4abc3a4d5440ea6faf4c8372511e5cb4160a95b918416235e1f9f6cdab9202cf
---

# [ReflectionProbe](ReflectionProbe.md).RenderProbe

[Switch to Manual](../Manual/class-ReflectionProbe.md "Go to ReflectionProbe Component in the Manual")

## Declaration

```csharp
public int RenderProbe(RenderTexture targetTexture = null);
```

### Parameters

| Parameter | Description |
| --- | --- |
| targetTexture | Target RenderTexture in which rendering should be done. Specifying null will update the probe's default texture. |

### Returns

**int**
An integer representing a RenderID which can subsequently be used to check if the probe has finished rendering while rendering in time-slice mode.  
  
 Additional resources: [IsFinishedRendering](ReflectionProbe.IsFinishedRendering.md)
Additional resources: [timeSlicingMode](ReflectionProbe-timeSlicingMode.md)

### Description

Refreshes the probe's cubemap.
