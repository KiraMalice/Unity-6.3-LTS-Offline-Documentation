---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PluginImporter.GetCompatibleWithAnyPlatform.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PluginImporter.GetCompatibleWithAnyPlatform.html"
source_sha256: 2bc9f5cfb680c68af4792a7d5140e43cfacf21979c30ffd4197ed51fc9084a94
---

# [PluginImporter](PluginImporter.md).GetCompatibleWithAnyPlatform

## Declaration

```csharp
public bool GetCompatibleWithAnyPlatform();
```

### Returns

**bool**
True if the plugin is flagged as being compatible with **Any Platform**, otherwise returns false.

### Description

Checks whether a plugin is flagged as being compatible with **Any Platform**.

This does not mean that all platforms are compatible, as some particular platforms might still be excluded or included.
Additional resources:[PluginImporter.SetCompatibleWithAnyPlatform](PluginImporter.SetCompatibleWithAnyPlatform.md).
