---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Screen-msaaSamples.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Screen-msaaSamples.html"
source_sha256: 345daf05ddc147f7646fb2de2d51eaaa1395f61c511c889592da272a85c7650c
---

# [Screen](Screen.md).msaaSamples

## Declaration

```csharp
public static int msaaSamples;
```

### Description

Get the requested MSAA sample count of the screen buffer.

Gets the sample count last requested by [SetMSAASamples](Screen.SetMSAASamples.md). This value might be different from the actual sample count that Unity uses for the render target during this frame, since Unity does not update the number of samples immediately. Depending on when in the frame you access this property, it might return the sample count of the current frame or the next frame. If the graphics API does not support the value provided, it uses the next highest supported value.
