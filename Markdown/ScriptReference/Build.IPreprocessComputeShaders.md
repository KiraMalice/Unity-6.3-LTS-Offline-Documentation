---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Build.IPreprocessComputeShaders.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Build.IPreprocessComputeShaders.html"
source_sha256: befb22df13d613023a725e6b9456cbd3360c03c8b4542576f0554496c4424850
---

# IPreprocessComputeShaders

interface in
UnityEditor.Build

  

Implements interfaces:[IOrderedCallback](Build.IOrderedCallback.md)

## Declaration

```csharp

```

### Description

Implement this interface to receive a callback before a compute shader is compiled.

For more information about build callbacks, refer to [Use build callbacks](../Manual/build-callbacks.md).

### Public Methods

| Method | Description |
| --- | --- |
| [OnProcessComputeShader](Build.IPreprocessComputeShaders.OnProcessComputeShader.md) | Implement this interface to receive a callback before Unity compiles a compute shader kernel into a build. |
