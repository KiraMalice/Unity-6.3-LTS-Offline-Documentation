---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.WebGL-initialMemorySize.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.WebGL-initialMemorySize.html"
source_sha256: 836bee520488992312b4110cccb97837f35c81e23f7758afef907416fbcf5930
---

# [PlayerSettings.WebGL](PlayerSettings.WebGL.md).initialMemorySize

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static int initialMemorySize;
```

### Description

Initial size of the WASM heap memory in MB.

The size in MB of heap memory that is availale for WebAssembly code (Recommended default: 32 MB). If the memory growth mode is set to none this is also the maximum size of available heap memory.
