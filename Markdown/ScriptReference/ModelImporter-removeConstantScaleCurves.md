---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ModelImporter-removeConstantScaleCurves.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ModelImporter-removeConstantScaleCurves.html"
source_sha256: 20b6a37d7b4cbf1feb236a9906c430c5c3cfd38f5c97666aced23a695676ba91
---

# [ModelImporter](ModelImporter.md).removeConstantScaleCurves

## Declaration

```csharp
public bool removeConstantScaleCurves;
```

### Description

Removes constant animation curves with values identical to the object initial scale value.

The FBX transform stack includes transform pivots that can be used to offset rotation and scaling transformations. When importing FBX content to Unity, transforms and animations are converted into a simpler transform stack and this operation can create additional animation curves. Enable this property to remove unnecessary scale curves.
