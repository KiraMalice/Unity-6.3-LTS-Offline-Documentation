---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SystemInfo-constantBufferOffsetAlignment.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SystemInfo-constantBufferOffsetAlignment.html"
source_sha256: 76841f1e7ae84c657824b4f2c2e560d97765b04d23d06dd262c98ab249fc7b2c
---

# [SystemInfo](SystemInfo.md).constantBufferOffsetAlignment

## Declaration

```csharp
public static int constantBufferOffsetAlignment;
```

### Description

Minimum buffer offset (in bytes) when binding a constant buffer using Shader.SetConstantBuffer or [Material.SetConstantBuffer](Material.SetConstantBuffer.md).

If the currently active renderer supports binding constant buffers directly (see [SystemInfo.supportsSetConstantBuffer](SystemInfo-supportsSetConstantBuffer.md)), and supports binding constant buffers with an offset, this property specifies the minimum required alignment in bytes for the offset parameter given to Shader.SetConstantBuffer etc. If this property is 0, the current renderer only supports binding constant buffers at offset 0 (for example, DX11 devices that do not expose DX11.1 features).
