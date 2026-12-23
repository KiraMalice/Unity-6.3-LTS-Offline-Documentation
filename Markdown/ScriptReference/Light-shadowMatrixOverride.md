---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Light-shadowMatrixOverride.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Light-shadowMatrixOverride.html"
source_sha256: 576a43e88da7ced01ce81ca0faf727f4c990df30a984bd115aade245346551ba
---

# [Light](Light.md).shadowMatrixOverride

[Switch to Manual](../Manual/class-Light.md "Go to Light Component in the Manual")

## Declaration

```csharp
public Matrix4x4 shadowMatrixOverride;
```

### Description

Matrix that overrides the regular light projection matrix during shadow culling. Unity uses this matrix if you set [Light.useShadowMatrixOverride](Light-useShadowMatrixOverride.md) to `true`.
