---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/HandleUtility.RenderPickingCallback.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/HandleUtility.RenderPickingCallback.html"
source_sha256: cbb85e9b4348a11971f25544eb00b97ffc67fa51db413d27f3be04dfdf2f009d
---

# [HandleUtility](HandleUtility.md).RenderPickingCallback

## Declaration

```csharp
public delegate RenderPickingResult RenderPickingCallback(InAttribute) args);
```

### Parameters

| Parameter | Description |
| --- | --- |
| args | The [RenderPickingArgs](RenderPickingArgs.md) struct that provides information what to render from this callback. |

### Description

The delegate type to use with [RegisterRenderPickingCallback](HandleUtility.RegisterRenderPickingCallback.md) and [UnregisterRenderPickingCallback](HandleUtility.UnregisterRenderPickingCallback.md).
