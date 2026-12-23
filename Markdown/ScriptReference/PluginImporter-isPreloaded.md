---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PluginImporter-isPreloaded.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PluginImporter-isPreloaded.html"
source_sha256: 973da32befa6fc74c5e7ae5320113b0b90b5578f899631a431d0589fd60c3763
---

# [PluginImporter](PluginImporter.md).isPreloaded

## Declaration

```csharp
public bool isPreloaded;
```

### Description

Is a native plugin loaded during startup or on demand?

You can use this to ensure that a plugin is loaded early in the startup phase instead of on first use.  
  
Plugins whose names are prefixed with one of the following strings are configured to be preloaded by default:
AudioPlugin, libAudioPlugin, GfxPlugin, libGfxPlugin, ProfilerPlugin, libProfilerPlugin.  
  
Note: Preloading is only supported for native plugins.
