---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ShaderPrecisionModel.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ShaderPrecisionModel.html"
source_sha256: 79105d54b3499fd49cbe26010c36b00b840312ad8e9a046839fc2adad71af355
---

# ShaderPrecisionModel

enumeration

## Declaration

```csharp

```

### Description

Options for the shader precision model.

This enumeration allows you to change two things: the default sampler precision and the definition of `half`.  
  
 The default sampler precision is only relevant to samplers that don't explicitly declare a precision. For example, `sampler2D` uses the default precision, but `sampler2D_float` uses full precision regardless of the default precision.  
  
 Regarding the shader type `half`, it is defined as either `float` or `min16float` (see [SL-DataTypesAndPrecision](../Manual/SL-DataTypesAndPrecision.md)). For the purpose of uploading data to buffers, including constant buffers, the size and alignment is 4 bytes in both cases.

### Properties

| Property | Description |
| --- | --- |
| [PlatformDefault](ShaderPrecisionModel.PlatformDefault.md) | Use the target platform defaults. The default sampler precision is half precision on mobile targets and full precision elsewhere. Also, shader type half is defined as min16float on mobile targets and float elsewhere. |
| [Unified](ShaderPrecisionModel.Unified.md) | Use full sampler precision by default, and explicitly declare when you want to use lower precision. Refer to SL-DataTypesAndPrecision for more information. In addition, half is defined as min16float on all platforms. This sets BuiltinShaderDefine.UNITY\_UNIFIED\_SHADER\_PRECISION\_MODEL when Unity compiles shaders. |
