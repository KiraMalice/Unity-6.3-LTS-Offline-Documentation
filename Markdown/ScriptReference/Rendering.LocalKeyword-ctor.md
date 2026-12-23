---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.LocalKeyword-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.LocalKeyword-ctor.html"
source_sha256: 8f75f928095097b322e7615c3f1bb036dd8d33207ebe9ccd3e6cb8195eb6c55b
---

# LocalKeyword Constructor

## Declaration

```csharp
public LocalKeyword(Shader shader,
string name);
```

### Parameters

| Parameter | Description |
| --- | --- |
| shader | The Shader to use. |
| name | The name of the local shader keyword. |

### Description

Initializes and returns a LocalKeyword struct that represents an existing local shader keyword for a given [Shader](Shader.md).

If the Shader declares a local shader keyword with the given name, Unity creates and returns a `LocalKeyword` struct that represents it. Otherwise, Unity still creates a struct, but throws an error.  
  
Additional resources: [Shader variants and keywords](../Manual/shader-variants-and-keywords.md), [IPreprocessShaders.OnProcessShader](Build.IPreprocessShaders.OnProcessShader.md).

---

## Declaration

```csharp
public LocalKeyword(ComputeShader shader,
string name);
```

### Parameters

| Parameter | Description |
| --- | --- |
| shader | The [ComputeShader](ComputeShader.md) to use. |
| name | The name of the local shader keyword. |

### Description

Initializes and returns a LocalKeyword struct that represents an existing local shader keyword for a given [ComputeShader](ComputeShader.md).

If the ComputeShader declares a local shader keyword with the given name, Unity creates and returns a `LocalKeyword` struct that represents it. Otherwise, Unity still creates a struct, but throws an error.  
  
Additional resources: [Shader variants and keywords](../Manual/shader-variants-and-keywords.md), [IPreprocessComputeShaders.OnProcessComputeShader](Build.IPreprocessComputeShaders.OnProcessComputeShader.md).

---

## Declaration

```csharp
public LocalKeyword(Rendering.RayTracingShader shader,
string name);
```

### Parameters

| Parameter | Description |
| --- | --- |
| shader | The [RayTracingShader](Rendering.RayTracingShader.md) to use. |
| name | The name of the local shader keyword. |

### Description

Initializes and returns a LocalKeyword struct that represents an existing local shader keyword for a given [RayTracingShader](Rendering.RayTracingShader.md).

If the RayTracingShader declares a local shader keyword with the given name, Unity creates and returns a `LocalKeyword` struct that represents it. Otherwise, Unity still creates a struct, but throws an error.  
  
Additional resources: [Shader variants and keywords](../Manual/shader-variants-and-keywords.md).
