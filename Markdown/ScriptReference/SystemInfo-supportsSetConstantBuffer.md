---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SystemInfo-supportsSetConstantBuffer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SystemInfo-supportsSetConstantBuffer.html"
source_sha256: b51b2b7e5fbb264e26652a86defd39b05254cd95a2dd757780c85db92e92f628
---

# [SystemInfo](SystemInfo.md).supportsSetConstantBuffer

## Declaration

```csharp
public static bool supportsSetConstantBuffer;
```

### Description

Does the current renderer support binding constant buffers directly? (Read Only)

Methods such as Shader.SetConstantBuffer and [Material.SetConstantBuffer](Material.SetConstantBuffer.md) allow overriding all shader parameters that reside in a given constant buffer with a custom GfxBuffer.
This property returns true if the currently active renderer supports binding constant buffers. It returns false if the render does not support such bindings.
