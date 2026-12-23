---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ModelImporter-resampleCurves.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ModelImporter-resampleCurves.html"
source_sha256: 0c3c227285f99cb276276678afe0fb4cae16153b6c8698779307f7bd9f6c06a6
---

# [ModelImporter](ModelImporter.md).resampleCurves

## Declaration

```csharp
public bool resampleCurves;
```

### Description

If set to false, the importer will not resample curves when possible.
Read more about [animation curve resampling](../Manual/AnimationEulerCurveImport.md).  
  
Notes:  
  
- Some unsupported FBX features (such as PreRotation or PostRotation on transforms) will override this setting. In these situations, animation curves will still be resampled even if the setting is disabled. For best results, avoid using PreRotation, PostRotation and GetRotationPivot.  
  
- This option was introduced in Version 5.3. Prior to this version, Unity's import behaviour was as if this option was always enabled. Therefore enabling the option gives the same behaviour as pre-5.3 animation import.
