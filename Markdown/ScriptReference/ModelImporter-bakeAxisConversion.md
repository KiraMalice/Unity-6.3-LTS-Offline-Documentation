---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ModelImporter-bakeAxisConversion.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ModelImporter-bakeAxisConversion.html"
source_sha256: c96e946c8db3e33f384607ffe5c032f3b3e48491674fa0a22ae74fb834880d13
---

# [ModelImporter](ModelImporter.md).bakeAxisConversion

## Declaration

```csharp
public bool bakeAxisConversion;
```

### Description

Computes the axis conversion on geometry and animation for Models defined in an axis system that differs from Unity's (left handed, Z forward, Y-up).   
When enabled, Unity transforms the geometry and animation data in order to convert the axis.   
When disabled, Unity transforms the root GameObject of the hierarchy in order to convert the axis.
