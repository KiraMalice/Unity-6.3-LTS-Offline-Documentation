---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.StencilState.SetZFailOperation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.StencilState.SetZFailOperation.html"
source_sha256: f3d35c20d281275f1949b201fb878046aae582a6ec71d3f7b559e4478b3f511b
---

# [StencilState](Rendering.StencilState.md).SetZFailOperation

## Declaration

```csharp
public void SetZFailOperation(Rendering.StencilOp value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| value | The value to set. |

### Description

What to do with the contents of the buffer if the stencil test passes, but the depth test fails.

Sets [zFailOperationBack](Rendering.StencilState-zFailOperationBack.md) and [zFailOperationFront](Rendering.StencilState-zFailOperationFront.md).
