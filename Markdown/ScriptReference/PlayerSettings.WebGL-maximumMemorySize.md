---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.WebGL-maximumMemorySize.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.WebGL-maximumMemorySize.html"
source_sha256: 13704dd3dadace16b59e98b242edad9b7c7bcc2f83eb86961ccf12387419bcfe
---

# [PlayerSettings.WebGL](PlayerSettings.WebGL.md).maximumMemorySize

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static int maximumMemorySize;
```

### Description

Maximum size of the WASM heap memory in MB.

The maximum size in MB of heap memory that is availale for WebAssembly code (Recommended default: 2048 MB). A maximum memory size of 2048 MB means that the heap can only grow to 2048 MB.
