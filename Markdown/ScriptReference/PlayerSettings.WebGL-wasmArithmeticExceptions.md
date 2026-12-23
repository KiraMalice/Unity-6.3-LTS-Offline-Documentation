---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.WebGL-wasmArithmeticExceptions.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.WebGL-wasmArithmeticExceptions.html"
source_sha256: 4fcb2eec8768ea9826403fc31696107ff1249e2e14332377e918bc56d63ef934
---

# [PlayerSettings.WebGL](PlayerSettings.WebGL.md).wasmArithmeticExceptions

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static WebGLWasmArithmeticExceptions wasmArithmeticExceptions;
```

### Description

The trapping mode for WebAssembly code.

WebAssembly code might throw an exception if you're using arithmetic operations like division by zero or rounding a very large float to an integer. Unity recommends using Throw mode to help detect for potential issues sooner.
