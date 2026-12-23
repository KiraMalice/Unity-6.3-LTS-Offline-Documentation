---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ModelImporter-fileScale.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ModelImporter-fileScale.html"
source_sha256: 2950f3355d0263f705e40715329dc60bcef27f3235b2013f3676f50855c37fbd
---

# [ModelImporter](ModelImporter.md).fileScale

## Declaration

```csharp
public float fileScale;
```

### Description

Scaling factor used when useFileScale is set to true (Read-only).

The scaling factor is based on the source of the model. For FBX files, the scaling factor is the multiplier that converts the unit of measurement, of the imported FBX file, to meters. For other file formats, the scaling factor is a constant:
- .3ds, .mb, .ma, .c4d, .lxo, .jas : 0.1
- .max : 1.0  
  
 Additional resources: [useFileScale](ModelImporter-useFileScale.md).
