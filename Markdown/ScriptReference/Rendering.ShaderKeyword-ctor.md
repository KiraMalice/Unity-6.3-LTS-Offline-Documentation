---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.ShaderKeyword-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.ShaderKeyword-ctor.html"
source_sha256: a8f6b6af8865d826ff2b1fc484c0b6ab8daf864d2e82ae43bbf56abf0c286d19
---

# ShaderKeyword Constructor

## Declaration

```csharp
public ShaderKeyword(string keywordName);
```

### Parameters

| Parameter | Description |
| --- | --- |
| keywordName | The name of the keyword. |

### Description

Initializes a new instance of the ShaderKeyword class from a shader global keyword name.

If you call this function and a keyword with the name you pass in does not exist, Unity creates one with that name. To get all the global keywords that already exist, use [Shader.globalKeywords](Shader-globalKeywords.md).  
  
Additional resources: [IPreprocessShaders.OnProcessShader](Build.IPreprocessShaders.OnProcessShader.md), [IPreprocessComputeShaders.OnProcessComputeShader](Build.IPreprocessComputeShaders.OnProcessComputeShader.md).

---

## Declaration

```csharp
public ShaderKeyword(Shader shader,
string keywordName);
```

### Parameters

| Parameter | Description |
| --- | --- |
| shader | The shader that declares the keyword. |
| keywordName | The name of the keyword. |

### Description

Initializes a new instance of the ShaderKeyword class from a local shader keyword name.

If the shader defines a local keyword with the given name, Unity creates a valid ShaderKeyword instance that represents the local keyword. Otherwise, Unity creates an invalid ShaderKeyword instance.  
  
Additional resources: Build.IPreprocessComputeShaders.OnProcessShader, [ShaderKeyword.IsValid](Rendering.ShaderKeyword.IsValid.md).

---

## Declaration

```csharp
public ShaderKeyword(ComputeShader shader,
string keywordName);
```

### Parameters

| Parameter | Description |
| --- | --- |
| shader | The compute shader that declares the local keyword. |
| keywordName | The name of the keyword. |

### Description

Initializes a new instance of the ShaderKeyword class from a local shader keyword name, and the compute shader that defines that local keyword.

If the compute shader defines a local keyword with the given name, Unity creates a valid ShaderKeyword instance that represents the local keyword. Otherwise, Unity creates an invalid ShaderKeyword instance.  
  
Additional resources: [IPreprocessComputeShaders.OnProcessComputeShader](Build.IPreprocessComputeShaders.OnProcessComputeShader.md), [ShaderKeyword.IsValid](Rendering.ShaderKeyword.IsValid.md).
