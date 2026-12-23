---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.BatchRendererGroup.GetConstantBufferMaxWindowSize.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.BatchRendererGroup.GetConstantBufferMaxWindowSize.html"
source_sha256: 0791a9265d8ca64ff33d06a4803376d066baffdb4ca85b4e86498bae9414579c
---

# [BatchRendererGroup](Rendering.BatchRendererGroup.md).GetConstantBufferMaxWindowSize

## Declaration

```csharp
public static int GetConstantBufferMaxWindowSize();
```

### Returns

**int**
The maximum window size in bytes.

### Description

Defines the maxiumum amount (in bytes) the BatchRendererGroup constant buffer window size is visible from the shader.

The BatchRendererGroup API is different from [SystemInfo.maxConstantBufferSize](SystemInfo-maxConstantBufferSize.md) because it uses Universal Buffer Objects (UBOs) in a different way from other rendering paths. This means it requires different size and alignment constraints on GL platforms.
