---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PluginImporter-isNativePlugin.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PluginImporter-isNativePlugin.html"
source_sha256: 6b3aff6644b8be8b7906426d4b6c529b9675fda2634aab0684020b84d6109d32
---

# [PluginImporter](PluginImporter.md).isNativePlugin

## Declaration

```csharp
public bool isNativePlugin;
```

### Description

Is plugin native or managed? Note: C++ libraries with CLR support are treated as native plugins, because Unity cannot load such libraries. You can still access them via P/Invoke.
