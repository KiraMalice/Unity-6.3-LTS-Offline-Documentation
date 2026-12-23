---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Input-penEventCount.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Input-penEventCount.html"
source_sha256: a1c1d534ddf5ed176e182eb26438653577fdae0177268e6472d92ccac14c1a16
---

# [Input](Input.md).penEventCount

## Declaration

```csharp
public static int penEventCount;
```

### Description

Returns the number of queued pen events that can be accessed by calling [[GetPenEvent()]].

**Note**: This API is part of the legacy Input Manager. The recommended best practice is that you don't use this API in new projects. For new projects, use the Input System package. To learn more about input, refer to [Input](../Manual/Input.md).  
  
The queue is cleared at the end of each frame.
