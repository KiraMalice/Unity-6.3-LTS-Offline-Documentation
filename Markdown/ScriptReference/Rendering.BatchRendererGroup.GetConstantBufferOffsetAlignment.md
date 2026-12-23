---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.BatchRendererGroup.GetConstantBufferOffsetAlignment.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.BatchRendererGroup.GetConstantBufferOffsetAlignment.html"
source_sha256: 012c6cc75b2b0d51df070535a74228e37e5880f708063a4baf39b6ae5e6df1cc
---

# [BatchRendererGroup](Rendering.BatchRendererGroup.md).GetConstantBufferOffsetAlignment

## Declaration

```csharp
public static int GetConstantBufferOffsetAlignment();
```

### Returns

**int**
The alignment (in bytes) you should use to offset any data in the Uniform Buffer Object (UBO).

### Description

The BatchRendererGroup API is different from [SystemInfo.constantBufferOffsetAlignment](SystemInfo-constantBufferOffsetAlignment.md) because it uses Universal Buffer Objects (UBOs) in a different way from other rendering paths. This means it requires different size and alignment constraints on GL platforms.
