---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.AddressMode.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.AddressMode.html"
source_sha256: 0cd33b57117a02fd970e01d79c84350ccccf8b3fd48034f073970d8dfdb6d8a2
---

# AddressMode

enumeration

## Declaration

```csharp

```

### Description

Specifies how the gradient is sampled when UV coordinates are outside the [0, 1] range.

[Wrap](UIElements.Wrap.md) repeats the gradient, creating a tiled effect.
Clamp extends the edge colors of the gradient beyond the [0, 1] range.
Mirror repeats the gradient, but mirrors it at every integer boundary, creating a seamless mirrored tiling.

### Properties

| Property | Description |
| --- | --- |
| [Wrap](UIElements.AddressMode.Wrap.md) | Repeats the gradient when sampling outside the [0, 1] range, creating a tiled effect. |
| [Clamp](UIElements.AddressMode.Clamp.md) | Extends the edge colors of the gradient beyond the [0, 1] range. |
| [Mirror](UIElements.AddressMode.Mirror.md) | Repeats the gradient, but mirrors it at every integer boundary, creating a seamless mirrored tiling. |
