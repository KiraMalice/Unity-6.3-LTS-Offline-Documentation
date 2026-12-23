---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.StencilState.SetPassOperation.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.StencilState.SetPassOperation.html"
source_sha256: 50a4b7139c2fdf592a755f76c533d8c350ce4b4ebdb632342ba00a158657ee15
---

# [StencilState](Rendering.StencilState.md).SetPassOperation

## Declaration

```csharp
public void SetPassOperation(Rendering.StencilOp value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| value | The value to set. |

### Description

What to do with the contents of the buffer if the stencil test (and the depth test) passes.

Sets [passOperationBack](Rendering.StencilState-passOperationBack.md) and [passOperationFront](Rendering.StencilState-passOperationFront.md).
