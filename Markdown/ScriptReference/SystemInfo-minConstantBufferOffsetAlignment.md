---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SystemInfo-minConstantBufferOffsetAlignment.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SystemInfo-minConstantBufferOffsetAlignment.html"
source_sha256: 8723d6bb4b050dd815aa32fb8c9cd8fa51936e0cf0c317a815ea1b33b8a044ce
---

**Removed**

# [SystemInfo](SystemInfo.md).minConstantBufferOffsetAlignment

## Declaration

```csharp
Obsolete 

public static bool minConstantBufferOffsetAlignment;
```

### Description

**Obsolete** - use [SystemInfo.constantBufferOffsetAlignment](SystemInfo-constantBufferOffsetAlignment.md) instead. Minimum buffer offset (in bytes) when binding a constant buffer using Shader.SetConstantBuffer or [Material.SetConstantBuffer](Material.SetConstantBuffer.md).

If the currently active renderer supports binding constant buffers directly (see [SystemInfo.supportsSetConstantBuffer](SystemInfo-supportsSetConstantBuffer.md)), and supports binding constant buffers with an offset, this property specifies the minimum required alignment in bytes for the offset parameter given to Shader.SetConstantBuffer etc. If this property is 0, the current renderer only supports binding constant buffers at offset 0 (for example, DX11 devices that do not expose DX11.1 features).
