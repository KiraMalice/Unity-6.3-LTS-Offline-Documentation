---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SystemInfo-supportsMultisampledShaderResolve.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SystemInfo-supportsMultisampledShaderResolve.html"
source_sha256: 3a5995c6488e34fca01f0e6cb30dcb874ee35c29103e5fbcd5bb7596efc0d49b
---

# [SystemInfo](SystemInfo.md).supportsMultisampledShaderResolve

## Declaration

```csharp
public static bool supportsMultisampledShaderResolve;
```

### Description

A Boolean that indicates whether the final sub pass of a multi-sampled native render pass can write to a single-sampled output attachment.

Returns `true` if the final sub pass can write to a single-sampled output attachment. Otherwise returns `false`.  
  
On platforms supporting multi-sampled shader resolve, the final sub pass of a render pass can be used to handle the resolve operation inside a shader, allowing extra processing on the resolved image without having to write to system memory first.  
  
If this property is `true`, the final sub pass doesn't have the usual restriction that native render pass attachments must have the same MSAA samples.
