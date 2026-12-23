---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.StencilOp.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.StencilOp.html"
source_sha256: ccf081e39365f4a88a5e83ecd0699dc3be0229f72efa8bb726affc2863ff06bc
---

# StencilOp

enumeration

## Declaration

```csharp

```

### Description

Specifies the operation that's performed on the stencil buffer when rendering.

### Properties

| Property | Description |
| --- | --- |
| [Keep](Rendering.StencilOp.Keep.md) | Keeps the current stencil value. |
| [Zero](Rendering.StencilOp.Zero.md) | Sets the stencil buffer value to zero. |
| [Replace](Rendering.StencilOp.Replace.md) | Replace the stencil buffer value with reference value (specified in the shader). |
| [IncrementSaturate](Rendering.StencilOp.IncrementSaturate.md) | Increments the current stencil buffer value. Clamps to the maximum representable unsigned value. |
| [DecrementSaturate](Rendering.StencilOp.DecrementSaturate.md) | Decrements the current stencil buffer value. Clamps to 0. |
| [Invert](Rendering.StencilOp.Invert.md) | Bitwise inverts the current stencil buffer value. |
| [IncrementWrap](Rendering.StencilOp.IncrementWrap.md) | Increments the current stencil buffer value. Wraps stencil buffer value to zero when incrementing the maximum representable unsigned value. |
| [DecrementWrap](Rendering.StencilOp.DecrementWrap.md) | Decrements the current stencil buffer value. Wraps stencil buffer value to the maximum representable unsigned value when decrementing a stencil buffer value of zero. |
