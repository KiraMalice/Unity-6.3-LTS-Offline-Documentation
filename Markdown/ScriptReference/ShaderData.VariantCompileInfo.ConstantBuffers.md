---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ShaderData.VariantCompileInfo.ConstantBuffers.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ShaderData.VariantCompileInfo.ConstantBuffers.html"
source_sha256: 0d72e2bab56ed8b2081fcf4b73348a6e93bff7c49492013927f825b1a022f05f
---

# [ShaderData.VariantCompileInfo](ShaderData.VariantCompileInfo.md).ConstantBuffers

## Declaration

```csharp
public ConstantBufferInfo[] ConstantBuffers;
```

### Description

Constant buffers the compiled variant uses (Read Only). Some platforms don't have constant buffers; however, Unity reports all global constants/uniforms in a single constant buffer.
