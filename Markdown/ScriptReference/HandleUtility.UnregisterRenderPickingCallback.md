---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/HandleUtility.UnregisterRenderPickingCallback.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/HandleUtility.UnregisterRenderPickingCallback.html"
source_sha256: 1f1ddb1c5c303f07e8f190230cfa20d0c61338e13d8315780a883cb369720d3a
---

# [HandleUtility](HandleUtility.md).UnregisterRenderPickingCallback

## Declaration

```csharp
public static bool UnregisterRenderPickingCallback(HandleUtility.RenderPickingCallback renderPickingCallback);
```

### Parameters

| Parameter | Description |
| --- | --- |
| renderPickingCallback | The delegate object to unregister from the callback. |

### Returns

**bool**
True if the unregistration succeeds. False if the callback is not registered.

### Description

Unregisters the callback that was previously registered for custom picking rendering.  
  
The method throws `InvalidOperationException` if you try to call it inside render picking callbacks.

Additional resources: [RegisterRenderPickingCallback](HandleUtility.RegisterRenderPickingCallback.md).
