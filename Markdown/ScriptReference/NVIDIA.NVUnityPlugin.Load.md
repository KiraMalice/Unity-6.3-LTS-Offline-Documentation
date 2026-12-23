---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/NVIDIA.NVUnityPlugin.Load.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/NVIDIA.NVUnityPlugin.Load.html"
source_sha256: 2dec48c5db6d270609d0415be0cfca914c11a28bb5aa4dfef5bd92d6e62f29ba
---

# [NVUnityPlugin](NVIDIA.NVUnityPlugin.md).Load

## Declaration

```csharp
public static bool Load();
```

### Returns

**bool**
Returns true if the function loaded the plugin successfully. Otherwise, returns false.

### Description

Attempts to dynamically load the plugin NVUnityPlugin.

The result this function returns is only valid the first time you call the function. If you call the function again, the result it returns is the same as the last value it returned. This function is only required if the user is not going throught the native package NVIDIA.
