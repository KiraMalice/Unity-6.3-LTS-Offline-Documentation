---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.DrawingSettings-fallbackMaterial.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.DrawingSettings-fallbackMaterial.html"
source_sha256: f535b8bfbd6d76022dd77157bbbe96352b3ca773e5fba223d50fb74a483c150f
---

# [DrawingSettings](Rendering.DrawingSettings.md).fallbackMaterial

## Declaration

```csharp
public Material fallbackMaterial;
```

### Description

Sets the Material to use for any drawers in this group that don't meet the requirements.

For Motion Vectors for Universal this would mean any drawer that has a Material with a Shader that does not have a Motion Vector Pass.
