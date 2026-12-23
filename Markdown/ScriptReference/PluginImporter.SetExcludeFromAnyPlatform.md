---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PluginImporter.SetExcludeFromAnyPlatform.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PluginImporter.SetExcludeFromAnyPlatform.html"
source_sha256: fe0f00617602d6a7dd9fc9fabcfd2225390f570c687879bdddc1d5483ac397d1
---

# [PluginImporter](PluginImporter.md).SetExcludeFromAnyPlatform

## Declaration

```csharp
public void SetExcludeFromAnyPlatform(string platformName,
bool excludedFromAny);
```

## Declaration

```csharp
public void SetExcludeFromAnyPlatform(BuildTarget platform,
bool excludedFromAny);
```

### Parameters

| Parameter | Description |
| --- | --- |
| platformName | Target platform. |

### Description

Exclude platform from compatible platforms when **Any Platform** is set to true.

Useful when you want to apply logic - "plugin is compatible with any platform except this platform".  
  
Note: [PluginImporter.SetCompatibleWithPlatform](PluginImporter.SetCompatibleWithPlatform.md) or [PluginImporter.SetCompatibleWithEditor](PluginImporter.SetCompatibleWithEditor.md) will override this setting.  
  
You can also use [PluginImporter.GetImporters](PluginImporter.GetImporters.md) to check whether or not your plugin is compatible with specific platforms.
