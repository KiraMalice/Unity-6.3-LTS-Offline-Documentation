---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.StencilState.SetFailOperation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.StencilState.SetFailOperation.html"
source_sha256: f305288bbdbb68b9a19f6d168ef6333bfb8e8e46db4e15daff959b29115279b0
---

# [StencilState](Rendering.StencilState.md).SetFailOperation

## Declaration

```csharp
public void SetFailOperation(Rendering.StencilOp value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| value | The value to set. |

### Description

What to do with the contents of the buffer if the stencil test fails.

Sets [failOperationBack](Rendering.StencilState-failOperationBack.md) and [failOperationFront](Rendering.StencilState-failOperationFront.md).
